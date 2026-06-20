"""
Behavioral Scorer
=================

Scores candidates based on engagement / availability signals from the
Redrob platform (redrob_signals).

This captures whether a candidate is *reachable* and *responsive* —
a critical signal that the JD explicitly calls out:

    "A perfect-on-paper candidate who hasn't logged in for 6 months
     and has a 5% recruiter response rate is, for hiring purposes,
     not actually available."

Sub-scores and their weights:
- recruiter_response_rate  (0.25)
- recency / last_active    (0.15)
- notice_period            (0.15)
- open_to_work             (0.10)
- interview_completion     (0.10)
- github_activity          (0.10)
- profile_completeness     (0.05)
- verification             (0.05)
- relocation_flexibility   (0.05)

Usage:
    score = score_behavioral(candidate)
    summary = get_behavioral_summary(candidate)
"""

import logging
from datetime import datetime, date
from typing import Any, Optional

logger = logging.getLogger(__name__)

# Reference date for recency calculations
REFERENCE_DATE: date = date(2026, 6, 1)

# Sub-score weights (must sum to 1.0)
BEHAVIORAL_WEIGHTS: dict[str, float] = {
    "response_rate": 0.25,
    "recency": 0.15,
    "notice_period": 0.15,
    "open_to_work": 0.10,
    "interview_completion": 0.10,
    "github_activity": 0.10,
    "profile_completeness": 0.05,
    "verification": 0.05,
    "relocation_flexibility": 0.05,
}


def _parse_date(date_str: Any) -> Optional[date]:
    """
    Parse a date string in common formats.

    Supports: YYYY-MM-DD, YYYY/MM/DD, DD-MM-YYYY, DD/MM/YYYY,
    YYYY-MM-DDTHH:MM:SS, ISO 8601 variants.

    Args:
        date_str: Date as a string or datetime-like object.

    Returns:
        date object, or None if parsing fails.
    """
    if isinstance(date_str, date):
        return date_str
    if isinstance(date_str, datetime):
        return date_str.date()
    if not isinstance(date_str, str) or not date_str.strip():
        return None

    date_str = date_str.strip()

    formats = [
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S.%fZ",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str[:len(date_str)], fmt).date()
        except (ValueError, TypeError):
            continue

    # Last resort: try just the first 10 chars as YYYY-MM-DD
    try:
        return datetime.strptime(date_str[:10], "%Y-%m-%d").date()
    except (ValueError, TypeError):
        logger.debug("Could not parse date: %s", date_str)
        return None


def _score_recency(last_active_str: Any) -> float:
    """
    Score platform recency based on last_active_date.

    Scoring tiers:
    - < 30 days ago  → 1.0
    - < 90 days ago  → 0.8
    - < 180 days ago → 0.5
    - < 365 days ago → 0.2
    - > 365 days ago → 0.0

    Args:
        last_active_str: Last active date (string or date object).

    Returns:
        Float score in [0, 1].
    """
    parsed = _parse_date(last_active_str)
    if parsed is None:
        return 0.3  # No data → low-neutral

    days_since = (REFERENCE_DATE - parsed).days

    if days_since < 0:
        # Future date (data issue) — treat as very recent
        return 1.0
    elif days_since < 30:
        return 1.0
    elif days_since < 90:
        return 0.8
    elif days_since < 180:
        return 0.5
    elif days_since < 365:
        return 0.2
    else:
        return 0.0


def _score_notice_period(days: Any) -> float:
    """
    Score notice period preference — shorter is better for this JD.

    Scoring:
    - ≤ 30 days → 1.0
    - ≤ 60 days → 0.7
    - ≤ 90 days → 0.4
    - > 90 days → 0.2

    Args:
        days: Notice period in days.

    Returns:
        Float score in [0, 1].
    """
    try:
        days = int(days)
    except (TypeError, ValueError):
        return 0.4  # Default to moderate

    if days <= 30:
        return 1.0
    elif days <= 60:
        return 0.7
    elif days <= 90:
        return 0.4
    else:
        return 0.2


def _score_github(github_score: Any) -> float:
    """
    Score GitHub activity.

    If github_activity_score is -1 or not present, return a neutral
    score of 0.3 (absence of signal ≠ negative signal).

    Args:
        github_score: GitHub activity score (0-100) or -1 for no data.

    Returns:
        Float score in [0, 1].
    """
    try:
        score = float(github_score)
    except (TypeError, ValueError):
        return 0.3

    if score < 0:
        return 0.3  # Neutral — no data

    return max(0.0, min(1.0, score / 100.0))


def _score_verification(signals: dict) -> float:
    """
    Score identity verification completeness.

    Averages three boolean flags: verified_email, verified_phone,
    linkedin_connected.

    Args:
        signals: redrob_signals dict.

    Returns:
        Float score in [0, 1].
    """
    verified_email = 1.0 if signals.get("verified_email", False) else 0.0
    verified_phone = 1.0 if signals.get("verified_phone", False) else 0.0
    linkedin = 1.0 if signals.get("linkedin_connected", False) else 0.0

    return (verified_email + verified_phone + linkedin) / 3.0


def _score_relocation(signals: dict) -> float:
    """
    Score relocation / work-mode flexibility.

    1.0 if willing_to_relocate OR preferred_work_mode is
    remote/flexible/hybrid; 0.5 otherwise.

    Args:
        signals: redrob_signals dict.

    Returns:
        Float score in [0, 1].
    """
    willing = signals.get("willing_to_relocate", False)
    work_mode = str(signals.get("preferred_work_mode", "")).lower().strip()

    flexible_modes = {"remote", "flexible", "hybrid"}

    if willing or work_mode in flexible_modes:
        return 1.0
    return 0.5


def score_behavioral(candidate: dict) -> float:
    """
    Compute a behavioral engagement score from redrob_signals.

    This is a weighted average of 9 sub-scores capturing platform
    activity, responsiveness, availability, and verification status.

    Args:
        candidate: Candidate data dict with 'redrob_signals' key.

    Returns:
        Float score in [0, 1].
    """
    signals = candidate.get("redrob_signals", {})

    # --- Compute sub-scores ---
    sub_scores: dict[str, float] = {}

    # 1. Response rate (direct use)
    sub_scores["response_rate"] = max(0.0, min(1.0, float(
        signals.get("recruiter_response_rate", 0.0) or 0.0
    )))

    # 2. Recency
    sub_scores["recency"] = _score_recency(
        signals.get("last_active_date")
    )

    # 3. Notice period
    sub_scores["notice_period"] = _score_notice_period(
        signals.get("notice_period_days", 90)
    )

    # 4. Open to work
    sub_scores["open_to_work"] = 1.0 if signals.get("open_to_work_flag", False) else 0.0

    # 5. Interview completion rate
    sub_scores["interview_completion"] = max(0.0, min(1.0, float(
        signals.get("interview_completion_rate", 0.5) or 0.5
    )))

    # 6. GitHub activity
    sub_scores["github_activity"] = _score_github(
        signals.get("github_activity_score", -1)
    )

    # 7. Profile completeness
    completeness = signals.get("profile_completeness_score", 50)
    try:
        sub_scores["profile_completeness"] = max(0.0, min(1.0, float(completeness) / 100.0))
    except (TypeError, ValueError):
        sub_scores["profile_completeness"] = 0.5

    # 8. Verification
    sub_scores["verification"] = _score_verification(signals)

    # 9. Relocation / work-mode flexibility
    sub_scores["relocation_flexibility"] = _score_relocation(signals)

    # --- Weighted sum ---
    total = sum(
        BEHAVIORAL_WEIGHTS[key] * sub_scores[key]
        for key in BEHAVIORAL_WEIGHTS
    )

    total = max(0.0, min(1.0, total))

    logger.debug(
        "Behavioral scorer — candidate: %s, sub_scores: %s, total: %.3f",
        candidate.get("candidate_id", "unknown"),
        {k: round(v, 3) for k, v in sub_scores.items()},
        total,
    )

    return round(total, 4)


def get_behavioral_summary(candidate: dict) -> dict[str, Any]:
    """
    Return key behavioral stats for reasoning generation.

    Provides a human-readable breakdown of the candidate's engagement
    signals, useful for generating explanations of why a candidate
    was ranked higher or lower.

    Args:
        candidate: Candidate data dict with 'redrob_signals' key.

    Returns:
        Dict with keys:
        - overall_score: the computed behavioral score
        - response_rate: raw recruiter response rate
        - last_active_date: raw date string
        - days_since_active: computed days since last activity
        - notice_period_days: raw notice period
        - open_to_work: boolean
        - github_activity: raw score or 'no_data'
        - profile_completeness: percentage
        - verification_status: dict of email/phone/linkedin flags
        - preferred_work_mode: string
        - willing_to_relocate: boolean
        - flags: list of notable flags (e.g. 'inactive', 'low_response_rate')
    """
    signals = candidate.get("redrob_signals", {})

    # Compute days since active
    last_active = signals.get("last_active_date")
    parsed_date = _parse_date(last_active)
    days_since = (REFERENCE_DATE - parsed_date).days if parsed_date else None

    # Build flags
    flags: list[str] = []

    response_rate = float(signals.get("recruiter_response_rate", 0.0) or 0.0)
    if response_rate < 0.2:
        flags.append("low_response_rate")

    if days_since is not None and days_since > 180:
        flags.append("inactive_6_months+")
    elif days_since is not None and days_since > 365:
        flags.append("inactive_1_year+")

    notice_days = signals.get("notice_period_days", 90)
    try:
        if int(notice_days) > 60:
            flags.append("long_notice_period")
    except (TypeError, ValueError):
        pass

    github_raw = signals.get("github_activity_score", -1)
    try:
        github_display: Any = float(github_raw) if float(github_raw) >= 0 else "no_data"
    except (TypeError, ValueError):
        github_display = "no_data"

    if signals.get("open_to_work_flag", False):
        flags.append("open_to_work")

    return {
        "overall_score": score_behavioral(candidate),
        "response_rate": response_rate,
        "last_active_date": last_active,
        "days_since_active": days_since,
        "notice_period_days": notice_days,
        "open_to_work": signals.get("open_to_work_flag", False),
        "github_activity": github_display,
        "profile_completeness": signals.get("profile_completeness_score", 50),
        "verification_status": {
            "verified_email": signals.get("verified_email", False),
            "verified_phone": signals.get("verified_phone", False),
            "linkedin_connected": signals.get("linkedin_connected", False),
        },
        "preferred_work_mode": signals.get("preferred_work_mode", "unknown"),
        "willing_to_relocate": signals.get("willing_to_relocate", False),
        "flags": flags,
    }
