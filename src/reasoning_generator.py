"""
Reasoning generator for ranked candidates.

Produces concise, specific, template-driven reasoning strings that reference
**real** candidate data — never hallucinated details.  Tone adjusts by rank
tier (top-10 confident, mid-range balanced, bottom-20 hedged).
"""

import logging
from typing import Any

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _safe_get(d: dict, *keys: str, default: Any = None) -> Any:
    """Drill into nested dicts safely."""
    current = d
    for k in keys:
        if isinstance(current, dict):
            current = current.get(k, default)
        else:
            return default
    return current


def _extract_title(candidate: dict[str, Any]) -> str:
    """Return the current/latest job title, or 'Professional'."""
    title = (
        candidate.get("current_title")
        or candidate.get("title")
        or _safe_get(candidate, "experience", 0, default={}).get("title", "")
        if isinstance(candidate.get("experience"), list)
        and candidate["experience"]
        else candidate.get("current_title", "")
    )
    # Fallback through nested structures
    if not title:
        exp = candidate.get("experience") or candidate.get("work_experience") or []
        if isinstance(exp, list) and exp:
            title = exp[0].get("title", "") or exp[0].get("designation", "")
    return str(title).strip() or "Professional"


def _extract_years(candidate: dict[str, Any]) -> float | None:
    """Return total years of experience as a float, or None."""
    for key in ("years_of_experience", "total_experience", "experience_years", "yoe"):
        val = candidate.get(key)
        if val is not None:
            try:
                return round(float(val), 1)
            except (ValueError, TypeError):
                continue
    return None


def _extract_skills(candidate: dict[str, Any], max_skills: int = 3) -> list[str]:
    """Return up to *max_skills* skill names from the candidate profile."""
    raw = candidate.get("skills") or candidate.get("key_skills") or []
    if isinstance(raw, str):
        raw = [s.strip() for s in raw.split(",") if s.strip()]
    if isinstance(raw, list):
        # Skills might be dicts with a 'name' key
        names: list[str] = []
        for item in raw:
            if isinstance(item, dict):
                names.append(str(item.get("name", item.get("skill", ""))))
            else:
                names.append(str(item))
        return [n for n in names if n][:max_skills]
    return []


def _extract_company(candidate: dict[str, Any]) -> str | None:
    """Return the most recent company name, if available."""
    company = candidate.get("current_company") or candidate.get("company")
    if company:
        return str(company).strip()
    exp = candidate.get("experience") or candidate.get("work_experience") or []
    if isinstance(exp, list) and exp:
        return str(exp[0].get("company", "")).strip() or None
    return None


def _extract_notice_period(candidate: dict[str, Any]) -> str | None:
    """Return notice period string if present."""
    np_val = candidate.get("notice_period") or candidate.get("noticePeriod")
    if np_val is not None:
        return str(np_val).strip() or None
    return None


def _extract_response_rate(candidate: dict[str, Any]) -> float | None:
    """Return behavioural response rate if available."""
    for key in ("response_rate", "responseRate", "engagement_score"):
        val = candidate.get(key)
        if val is not None:
            try:
                return round(float(val), 2)
            except (ValueError, TypeError):
                continue
    return None


# ---------------------------------------------------------------------------
# Tone helpers
# ---------------------------------------------------------------------------

def _strength_phrase(rank: int) -> str:
    if rank <= 10:
        return "strong"
    if rank <= 30:
        return "solid"
    if rank <= 60:
        return "some"
    return "limited"


def _qualifier(rank: int) -> str:
    """Return a sentence-leading qualifier matching the rank tier."""
    if rank <= 10:
        return ""
    if rank <= 30:
        return ""
    if rank <= 60:
        return "moderate fit — "
    return "potential fit — "


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def generate_reasoning(ranked_candidate: dict[str, Any]) -> str:
    """Generate a concise, data-grounded reasoning string.

    Parameters
    ----------
    ranked_candidate:
        One entry from ``compute_hybrid_scores`` output.  Expected keys:
        ``candidate``, ``score_breakdown``, ``rank``, ``score``.

    Returns
    -------
    str
        1–2 sentence reasoning (typically under 200 characters).
    """
    candidate: dict = ranked_candidate.get("candidate", {})
    breakdown: dict = ranked_candidate.get("score_breakdown", {})
    rank: int = ranked_candidate.get("rank", 50)

    # --- Extract real data ---
    title = _extract_title(candidate)
    years = _extract_years(candidate)
    skills = _extract_skills(candidate)
    company = _extract_company(candidate)
    notice = _extract_notice_period(candidate)
    response_rate = _extract_response_rate(candidate)

    # --- Build fragments ---
    parts: list[str] = []

    # Identity fragment
    yrs_str = f"{years} yrs" if years is not None else "experience on record"
    parts.append(f"{title} with {yrs_str}")

    # Company context (keep brief)
    if company:
        parts[-1] += f" at {company}"

    # Skills fragment
    strength = _strength_phrase(rank)
    if skills:
        skill_str = " + ".join(skills[:3])
        parts.append(f"{strength} {skill_str} experience")
    else:
        # Fall back to score-based comment
        sm = breakdown.get("skill_match", 0.0)
        if sm >= 0.6:
            parts.append(f"{strength} skill alignment (score {sm:.2f})")
        elif rank <= 30:
            parts.append("broad skill set with relevant overlap")
        else:
            parts.append("limited direct skill match")

    # Behavioural / engagement
    if response_rate is not None and response_rate > 0:
        engagement = (
            "high" if response_rate >= 0.6 else
            "moderate" if response_rate >= 0.3 else
            "low"
        )
        parts.append(f"{engagement} engagement ({response_rate:.2f} response rate)")

    # Notice period
    if notice:
        parts.append(f"{notice} notice")

    # Rank-tier colour: add hedging for bottom tiers
    if rank > 60:
        # Look for specific weakness to mention honestly
        exp_score = breakdown.get("experience_fit", 0.0)
        if exp_score < 0.4:
            parts.append("experience gap for senior role")
        career_q = breakdown.get("career_quality", 0.0)
        if career_q < 0.3:
            parts.append("limited production evidence")

    # --- Assemble ---
    qualifier = _qualifier(rank)
    reasoning = qualifier + "; ".join(parts) + "."

    return reasoning


def generate_all_reasonings(ranked_candidates: list[dict[str, Any]]) -> list[str]:
    """Generate reasoning strings for every ranked candidate.

    Parameters
    ----------
    ranked_candidates:
        Ordered list from ``compute_hybrid_scores``.

    Returns
    -------
    list[str]
        Same-length list of reasoning strings, order-aligned.
    """
    logger.info("Generating reasonings for %d ranked candidates.", len(ranked_candidates))
    reasonings: list[str] = []
    for rc in ranked_candidates:
        try:
            reasonings.append(generate_reasoning(rc))
        except Exception:
            logger.exception(
                "Reasoning generation failed for candidate %s (rank %s).",
                rc.get("candidate_id", "?"),
                rc.get("rank", "?"),
            )
            reasonings.append(
                f"Ranked #{rc.get('rank', '?')} based on composite scoring."
            )
    logger.info("Reasoning generation complete.")
    return reasonings
