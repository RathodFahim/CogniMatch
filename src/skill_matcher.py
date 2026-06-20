"""
Skill Matcher
=============

Fuzzy skill matching between candidate profiles and JD skill requirements.

Performs case-insensitive substring matching of required/preferred skill
keywords against:
1. Candidate's explicit skills list (with proficiency weighting)
2. Candidate's career history descriptions
3. Candidate's profile summary

Also integrates skill_assessment_scores from redrob_signals when available.

Usage:
    score = score_skill_match(candidate, required_skills, preferred_skills)
    details = get_matched_skills(candidate, required_skills, preferred_skills)
"""

import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Proficiency → weight mapping
# ---------------------------------------------------------------------------
PROFICIENCY_WEIGHTS: dict[str, float] = {
    "expert": 1.0,
    "advanced": 0.8,
    "intermediate": 0.5,
    "beginner": 0.2,
}

# Default weight when proficiency is unknown or not provided
DEFAULT_PROFICIENCY_WEIGHT: float = 0.5

# Weight given when a skill is found only in profile text (summary,
# career descriptions) but not in the explicit skills list
TEXT_ONLY_SKILL_WEIGHT: float = 0.3

# Required vs preferred score blending
REQUIRED_WEIGHT: float = 0.7
PREFERRED_WEIGHT: float = 0.3


def _extract_profile_text(candidate: dict) -> str:
    """
    Concatenate all searchable profile text from a candidate.

    Includes summary, headline, and all career history descriptions.

    Args:
        candidate: Candidate data dict.

    Returns:
        Lowercased concatenated text.
    """
    parts: list[str] = []

    profile = candidate.get("profile", {})
    if profile.get("summary"):
        parts.append(profile["summary"])
    if profile.get("headline"):
        parts.append(profile["headline"])

    for job in candidate.get("career_history", []):
        if job.get("description"):
            parts.append(job["description"])

    return " ".join(parts).lower()


def _get_skills_map(candidate: dict) -> dict[str, dict]:
    """
    Build a lookup map of candidate skills keyed by lowercased name.

    Args:
        candidate: Candidate data dict.

    Returns:
        Dict mapping lowercased skill name → skill dict with keys:
        name, proficiency, endorsements, duration_months.
    """
    skills_map: dict[str, dict] = {}
    for skill in candidate.get("skills", []):
        name = skill.get("name", "").strip()
        if name:
            skills_map[name.lower()] = skill
    return skills_map


def _match_skill_keyword(
    keyword: str,
    skills_map: dict[str, dict],
    profile_text: str,
    assessment_scores: dict,
) -> tuple[float, str]:
    """
    Check if a skill keyword matches a candidate's profile.

    Matching priority:
    1. Explicit skills list (substring match) → proficiency weight
    2. Profile text (summary + career descriptions) → TEXT_ONLY_SKILL_WEIGHT
    3. No match → 0.0

    If skill_assessment_scores contains a relevant score, it is used
    as a multiplier on the matched weight.

    Args:
        keyword: Lowercased skill keyword to search for.
        skills_map: Candidate's skills keyed by lowercased name.
        profile_text: Lowercased concatenated profile text.
        assessment_scores: Dict of skill assessment scores from redrob_signals.

    Returns:
        Tuple of (weight, match_source) where match_source is
        'skills_list', 'profile_text', or 'none'.
    """
    keyword_lower = keyword.lower().strip()

    # --- 1. Check explicit skills list (substring match) ---
    best_weight = 0.0
    matched_in_skills = False

    for skill_name, skill_data in skills_map.items():
        if keyword_lower in skill_name or skill_name in keyword_lower:
            proficiency = skill_data.get("proficiency", "").lower().strip()
            weight = PROFICIENCY_WEIGHTS.get(proficiency, DEFAULT_PROFICIENCY_WEIGHT)
            if weight > best_weight:
                best_weight = weight
            matched_in_skills = True

    if matched_in_skills:
        # Apply assessment score multiplier if available
        best_weight = _apply_assessment_multiplier(
            keyword_lower, best_weight, assessment_scores
        )
        return best_weight, "skills_list"

    # --- 2. Check profile text (summary + career descriptions) ---
    if keyword_lower in profile_text:
        weight = TEXT_ONLY_SKILL_WEIGHT
        weight = _apply_assessment_multiplier(
            keyword_lower, weight, assessment_scores
        )
        return weight, "profile_text"

    # --- 3. No match ---
    return 0.0, "none"


def _apply_assessment_multiplier(
    keyword: str,
    base_weight: float,
    assessment_scores: dict,
) -> float:
    """
    If the candidate has an assessment score for a relevant skill,
    use it as a validation multiplier (assessment_score / 100).

    The multiplier is applied additively with a blend:
    result = base_weight * (0.7 + 0.3 * (assessment_score / 100))

    This means a perfect assessment score (100) gives the full weight,
    while a zero score reduces it by 30%.

    Args:
        keyword: The skill keyword being matched.
        base_weight: The base proficiency weight.
        assessment_scores: Dict mapping skill names to scores (0-100).

    Returns:
        Adjusted weight.
    """
    if not assessment_scores:
        return base_weight

    # Try direct match and substring match in assessment keys
    for assess_key, assess_score in assessment_scores.items():
        assess_key_lower = assess_key.lower()
        if keyword in assess_key_lower or assess_key_lower in keyword:
            try:
                normalized = float(assess_score) / 100.0
                multiplier = 0.7 + 0.3 * normalized
                return base_weight * multiplier
            except (TypeError, ValueError):
                continue

    return base_weight


def score_skill_match(
    candidate: dict,
    required_skills: list[str],
    preferred_skills: list[str],
) -> float:
    """
    Compute a fuzzy skill match score for a candidate against JD requirements.

    The score blends required skill coverage (70% weight) with preferred
    skill coverage (30% weight).  Each matched skill is weighted by
    proficiency level and optionally validated by assessment scores.

    Args:
        candidate: Candidate data dict with keys: skills, career_history,
                   profile (summary, headline), redrob_signals.
        required_skills: List of required skill keywords (lowercased).
        preferred_skills: List of preferred skill keywords (lowercased).

    Returns:
        Float score in [0, 1].
    """
    if not required_skills and not preferred_skills:
        logger.warning("Both required and preferred skill lists are empty — returning 0.0.")
        return 0.0

    skills_map = _get_skills_map(candidate)
    profile_text = _extract_profile_text(candidate)

    # Extract assessment scores from redrob_signals
    signals = candidate.get("redrob_signals", {})
    assessment_scores: dict = signals.get("skill_assessment_scores", {})

    # --- Score required skills ---
    required_score = 0.0
    if required_skills:
        required_total = 0.0
        for keyword in required_skills:
            weight, _ = _match_skill_keyword(
                keyword, skills_map, profile_text, assessment_scores
            )
            required_total += weight
        required_score = required_total / len(required_skills)

    # --- Score preferred skills ---
    preferred_score = 0.0
    if preferred_skills:
        preferred_total = 0.0
        for keyword in preferred_skills:
            weight, _ = _match_skill_keyword(
                keyword, skills_map, profile_text, assessment_scores
            )
            preferred_total += weight
        preferred_score = preferred_total / len(preferred_skills)

    # --- Blend ---
    final_score = REQUIRED_WEIGHT * required_score + PREFERRED_WEIGHT * preferred_score

    # Clamp to [0, 1]
    final_score = max(0.0, min(1.0, final_score))

    logger.debug(
        "Skill match — required: %.3f, preferred: %.3f, final: %.3f (candidate: %s)",
        required_score,
        preferred_score,
        final_score,
        candidate.get("candidate_id", "unknown"),
    )

    return final_score


def get_matched_skills(
    candidate: dict,
    required_skills: list[str],
    preferred_skills: list[str],
) -> dict[str, list[str]]:
    """
    Return detailed skill match breakdown for reasoning generation.

    Args:
        candidate: Candidate data dict.
        required_skills: List of required skill keywords.
        preferred_skills: List of preferred skill keywords.

    Returns:
        Dict with keys:
        - matched_required: list of matched required skill keywords
        - matched_preferred: list of matched preferred skill keywords
        - missing_required: list of unmatched required skill keywords
        - matched_required_details: list of dicts with keyword, weight, source
        - matched_preferred_details: list of dicts with keyword, weight, source
    """
    skills_map = _get_skills_map(candidate)
    profile_text = _extract_profile_text(candidate)

    signals = candidate.get("redrob_signals", {})
    assessment_scores: dict = signals.get("skill_assessment_scores", {})

    matched_required: list[str] = []
    matched_required_details: list[dict] = []
    missing_required: list[str] = []

    for keyword in required_skills:
        weight, source = _match_skill_keyword(
            keyword, skills_map, profile_text, assessment_scores
        )
        if weight > 0:
            matched_required.append(keyword)
            matched_required_details.append({
                "keyword": keyword,
                "weight": round(weight, 3),
                "source": source,
            })
        else:
            missing_required.append(keyword)

    matched_preferred: list[str] = []
    matched_preferred_details: list[dict] = []

    for keyword in preferred_skills:
        weight, source = _match_skill_keyword(
            keyword, skills_map, profile_text, assessment_scores
        )
        if weight > 0:
            matched_preferred.append(keyword)
            matched_preferred_details.append({
                "keyword": keyword,
                "weight": round(weight, 3),
                "source": source,
            })

    return {
        "matched_required": matched_required,
        "matched_preferred": matched_preferred,
        "missing_required": missing_required,
        "matched_required_details": matched_required_details,
        "matched_preferred_details": matched_preferred_details,
    }
