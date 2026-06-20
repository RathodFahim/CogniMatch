"""
Honeypot candidate detector.

The dataset contains ~80 synthetically generated "honeypot" candidates with
subtly impossible profiles.  This module implements a battery of heuristic
checks to flag them so they can be excluded (or penalised) before final
ranking.

Each heuristic returns a human-readable reason string when triggered; a
candidate is classified as a honeypot if the combined evidence exceeds a
threshold.
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Thresholds (tunable)
# ---------------------------------------------------------------------------
_EXPERT_LOW_DURATION_THRESHOLD = 3          # months
_EXPERT_LOW_DURATION_MIN_COUNT = 5          # flags needed for this rule
_EXPERT_ZERO_DURATION_FLAG = True           # even 1 is suspicious
_EXPERT_MANY_LOW_ENDORSEMENTS_SKILLS = 8    # expert skills count
_EXPERT_MANY_LOW_ENDORSEMENTS_TOTAL = 10    # total endorsements ceiling
_CAREER_DURATION_TOLERANCE_MONTHS = 36      # 3 years tolerance
_ALL_EXPERT_THRESHOLD = 10                  # having 10+ all-expert skills
_ASSESSMENT_CONTRADICTION_CEILING = 15      # score below this vs expert prof


def is_honeypot(candidate: dict) -> bool:
    """Return ``True`` if *candidate* looks like a honeypot profile.

    A candidate is flagged when **any** heuristic fires.  For a full
    breakdown use :func:`get_honeypot_reasons`.

    Args:
        candidate: A single candidate record (parsed JSON dict).
    """
    reasons = get_honeypot_reasons(candidate)
    if reasons:
        cid = candidate.get("candidate_id", "UNKNOWN")
        logger.info(
            "Honeypot detected: %s — reasons: %s",
            cid,
            "; ".join(reasons),
        )
    return len(reasons) > 0


def get_honeypot_reasons(candidate: dict) -> list[str]:
    """Return a list of human-readable reasons why *candidate* may be a honeypot.

    An empty list means the candidate passed all checks.

    Args:
        candidate: A single candidate record (parsed JSON dict).

    Returns:
        List of reason strings (empty → not a honeypot).
    """
    reasons: list[str] = []

    skills: list[dict] = candidate.get("skills", [])
    career: list[dict] = candidate.get("career_history", [])
    profile: dict = candidate.get("profile", {})
    redrob: dict = candidate.get("redrob_signals", {})

    # ------------------------------------------------------------------
    # 1. Expert proficiency with trivially short duration (≤ 3 months)
    # ------------------------------------------------------------------
    expert_low_duration_count = sum(
        1
        for s in skills
        if s.get("proficiency", "").lower() == "expert"
        and _safe_int(s.get("duration_months", 0)) <= _EXPERT_LOW_DURATION_THRESHOLD
    )
    if expert_low_duration_count >= _EXPERT_LOW_DURATION_MIN_COUNT:
        reasons.append(
            f"{expert_low_duration_count} skills listed as 'expert' with "
            f"≤{_EXPERT_LOW_DURATION_THRESHOLD} months duration"
        )

    # ------------------------------------------------------------------
    # 2. Expert / advanced proficiency with exactly 0 months duration
    # ------------------------------------------------------------------
    if _EXPERT_ZERO_DURATION_FLAG:
        zero_dur_skills: list[str] = [
            s.get("name", "?")
            for s in skills
            if s.get("proficiency", "").lower() in ("expert", "advanced")
            and _safe_int(s.get("duration_months", 0)) == 0
        ]
        if zero_dur_skills:
            reasons.append(
                f"{len(zero_dur_skills)} expert/advanced skill(s) with 0 "
                f"months duration: {', '.join(zero_dur_skills[:5])}"
            )

    # ------------------------------------------------------------------
    # 3. Many expert skills but almost no endorsements
    # ------------------------------------------------------------------
    expert_count = sum(
        1
        for s in skills
        if s.get("proficiency", "").lower() == "expert"
    )
    total_endorsements = sum(_safe_int(s.get("endorsements", 0)) for s in skills)

    if (
        expert_count >= _EXPERT_MANY_LOW_ENDORSEMENTS_SKILLS
        and total_endorsements < _EXPERT_MANY_LOW_ENDORSEMENTS_TOTAL
    ):
        reasons.append(
            f"{expert_count} expert skills but only {total_endorsements} "
            f"total endorsements"
        )

    # ------------------------------------------------------------------
    # 4. Inconsistent career duration vs. stated years of experience
    # ------------------------------------------------------------------
    yoe = float(profile.get("years_of_experience", 0))
    total_career_months = sum(_safe_int(j.get("duration_months", 0)) for j in career)
    expected_months = yoe * 12
    if expected_months > 0 or total_career_months > 0:
        diff = abs(total_career_months - expected_months)
        if diff > _CAREER_DURATION_TOLERANCE_MONTHS:
            reasons.append(
                f"Career duration mismatch: {total_career_months} months in "
                f"career history vs {expected_months:.0f} months from "
                f"{yoe} stated YoE (diff={diff:.0f} months)"
            )

    # ------------------------------------------------------------------
    # 5. Assessment scores contradicting proficiency
    # ------------------------------------------------------------------
    assessment_scores: dict[str, Any] = redrob.get(
        "skill_assessment_scores", {}
    )
    if assessment_scores:
        skill_prof_map: dict[str, str] = {
            s.get("name", "").lower().strip(): s.get("proficiency", "").lower()
            for s in skills
            if s.get("name")
        }
        contradictions: list[str] = []
        for skill_name, score in assessment_scores.items():
            score_val = _safe_float(score)
            prof = skill_prof_map.get(skill_name.lower().strip(), "")
            if prof == "expert" and score_val < _ASSESSMENT_CONTRADICTION_CEILING:
                contradictions.append(
                    f"{skill_name}(prof=expert, score={score_val:.0f})"
                )
        if contradictions:
            reasons.append(
                f"Assessment contradictions: {'; '.join(contradictions[:5])}"
            )

    # ------------------------------------------------------------------
    # 6. 10+ skills ALL at expert level
    # ------------------------------------------------------------------
    if expert_count >= _ALL_EXPERT_THRESHOLD:
        total_skills = len(skills)
        non_expert = total_skills - expert_count
        # Flag only if the overwhelming majority are expert
        if non_expert <= 2:
            reasons.append(
                f"{expert_count}/{total_skills} skills at expert level "
                f"(only {non_expert} non-expert)"
            )

    return reasons


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _safe_int(value: Any) -> int:
    """Coerce *value* to ``int``, returning 0 on failure."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _safe_float(value: Any) -> float:
    """Coerce *value* to ``float``, returning 0.0 on failure."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0
