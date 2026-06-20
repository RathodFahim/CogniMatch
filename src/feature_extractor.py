"""
Feature extraction utilities for candidate profiles.

Two complementary views of every candidate are produced:

1. **Free-text blob** (``build_profile_text``) — a single string that
   concatenates all textual fields for TF-IDF / BM25 vectorisation.
2. **Structured feature dict** (``extract_structured_features``) — a flat
   dictionary of pre-parsed fields used by rule-based scoring components.
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# 1. Free-text profile builder
# ---------------------------------------------------------------------------

def build_profile_text(candidate: dict) -> str:
    """Concatenate all textual candidate fields into a single searchable blob.

    The output is **not** lowercased — leave casing decisions to the
    downstream vectoriser so that TF-IDF and BM25 can apply their own
    normalisation.

    Sections are separated by newlines so that token boundaries are clean.

    Args:
        candidate: A single candidate record (parsed JSON dict).

    Returns:
        A multi-line string suitable for TF-IDF / BM25 indexing.
    """
    parts: list[str] = []

    # --- Profile-level fields ---
    profile: dict = candidate.get("profile", {})
    _append_if(parts, profile.get("headline"))
    _append_if(parts, profile.get("summary"))
    _append_if(parts, profile.get("current_title"))
    _append_if(parts, profile.get("current_industry"))

    # --- Career history ---
    for job in candidate.get("career_history", []):
        title = job.get("title", "")
        company = job.get("company", "")
        desc = job.get("description", "")
        industry = job.get("industry", "")
        parts.append(f"{title} at {company}".strip())
        _append_if(parts, desc)
        _append_if(parts, industry)

    # --- Skills ---
    for skill in candidate.get("skills", []):
        name = skill.get("name", "")
        proficiency = skill.get("proficiency", "")
        if name:
            parts.append(f"{name} ({proficiency})" if proficiency else name)

    # --- Education ---
    for edu in candidate.get("education", []):
        degree = edu.get("degree", "")
        field = edu.get("field_of_study", "")
        institution = edu.get("institution", "")
        parts.append(f"{degree} {field} {institution}".strip())

    # --- Certifications ---
    for cert in candidate.get("certifications", []):
        cert_name = cert.get("name", "")
        issuer = cert.get("issuer", "")
        if cert_name:
            parts.append(f"{cert_name} ({issuer})" if issuer else cert_name)

    return "\n".join(p for p in parts if p)


# ---------------------------------------------------------------------------
# 2. Structured feature extractor
# ---------------------------------------------------------------------------

def extract_structured_features(candidate: dict) -> dict[str, Any]:
    """Extract structured fields into a flat dict for rule-based scoring.

    The returned dictionary includes pre-parsed values that downstream
    scorers can consume directly without re-traversing the raw candidate
    JSON.

    Args:
        candidate: A single candidate record (parsed JSON dict).

    Returns:
        A flat dictionary with keys documented inline below.
    """
    profile: dict = candidate.get("profile", {})
    redrob: dict = candidate.get("redrob_signals", {})
    career: list[dict] = candidate.get("career_history", [])
    education: list[dict] = candidate.get("education", [])
    skills_raw: list[dict] = candidate.get("skills", [])
    certifications: list[dict] = candidate.get("certifications", [])
    languages: list[dict] = candidate.get("languages", [])

    # ── Skills ───────────────────────────────────────────────────────────
    skill_names: set[str] = {
        s.get("name", "").lower().strip()
        for s in skills_raw
        if s.get("name")
    }
    skill_proficiencies: dict[str, str] = {
        s.get("name", "").lower().strip(): s.get("proficiency", "").lower()
        for s in skills_raw
        if s.get("name")
    }
    skill_durations: dict[str, int] = {
        s.get("name", "").lower().strip(): int(s.get("duration_months", 0))
        for s in skills_raw
        if s.get("name")
    }
    skill_endorsements: dict[str, int] = {
        s.get("name", "").lower().strip(): int(s.get("endorsements", 0))
        for s in skills_raw
        if s.get("name")
    }
    total_endorsements: int = sum(skill_endorsements.values())
    expert_skill_count: int = sum(
        1 for p in skill_proficiencies.values() if p == "expert"
    )
    advanced_skill_count: int = sum(
        1 for p in skill_proficiencies.values() if p == "advanced"
    )

    # ── Career ───────────────────────────────────────────────────────────
    career_companies: list[str] = [
        j.get("company", "").lower().strip() for j in career
    ]
    career_titles: list[str] = [
        j.get("title", "").lower().strip() for j in career
    ]
    career_durations: list[int] = [
        int(j.get("duration_months", 0)) for j in career
    ]
    total_career_months: int = sum(career_durations)
    num_jobs: int = len(career)
    avg_tenure_months: float = (
        total_career_months / num_jobs if num_jobs else 0.0
    )
    current_jobs: list[dict] = [j for j in career if j.get("is_current")]

    # ── Education ────────────────────────────────────────────────────────
    education_tiers: list[str] = [
        e.get("tier", "").lower().strip() for e in education
    ]
    best_tier: str = _best_education_tier(education_tiers)
    education_fields: list[str] = [
        e.get("field_of_study", "").lower().strip() for e in education
    ]
    education_degrees: list[str] = [
        e.get("degree", "").lower().strip() for e in education
    ]

    # ── Redrob signals ───────────────────────────────────────────────────
    salary_range: dict = redrob.get("expected_salary_range_inr_lpa", {})
    assessment_scores: dict = redrob.get("skill_assessment_scores", {})

    return {
        # Identifiers
        "candidate_id": candidate.get("candidate_id", ""),
        # Profile
        "years_of_experience": float(profile.get("years_of_experience", 0)),
        "current_title": profile.get("current_title", "").lower().strip(),
        "current_company": profile.get("current_company", "").lower().strip(),
        "current_company_size": profile.get("current_company_size", ""),
        "current_industry": profile.get("current_industry", "").lower().strip(),
        "location": profile.get("location", "").lower().strip(),
        "country": profile.get("country", "").lower().strip(),
        # Skills
        "skill_names": skill_names,
        "skill_proficiencies": skill_proficiencies,
        "skill_durations": skill_durations,
        "skill_endorsements": skill_endorsements,
        "total_endorsements": total_endorsements,
        "expert_skill_count": expert_skill_count,
        "advanced_skill_count": advanced_skill_count,
        "num_skills": len(skill_names),
        # Career
        "career_companies": career_companies,
        "career_titles": career_titles,
        "career_durations": career_durations,
        "total_career_months": total_career_months,
        "num_jobs": num_jobs,
        "avg_tenure_months": avg_tenure_months,
        "current_jobs": current_jobs,
        # Education
        "education_tiers": education_tiers,
        "best_education_tier": best_tier,
        "education_fields": education_fields,
        "education_degrees": education_degrees,
        "num_certifications": len(certifications),
        "certification_names": [
            c.get("name", "").lower().strip() for c in certifications
        ],
        # Languages
        "languages": {
            l.get("language", "").lower(): l.get("proficiency", "").lower()
            for l in languages
            if l.get("language")
        },
        # Redrob signals (flat)
        "profile_completeness_score": float(
            redrob.get("profile_completeness_score", 0)
        ),
        "open_to_work": bool(redrob.get("open_to_work_flag", False)),
        "notice_period_days": int(redrob.get("notice_period_days", 0)),
        "expected_salary_min": float(salary_range.get("min", 0)),
        "expected_salary_max": float(salary_range.get("max", 0)),
        "preferred_work_mode": redrob.get("preferred_work_mode", "").lower(),
        "willing_to_relocate": bool(redrob.get("willing_to_relocate", False)),
        "github_activity_score": float(
            redrob.get("github_activity_score", 0)
        ),
        "recruiter_response_rate": float(
            redrob.get("recruiter_response_rate", 0)
        ),
        "avg_response_time_hours": float(
            redrob.get("avg_response_time_hours", 0)
        ),
        "interview_completion_rate": float(
            redrob.get("interview_completion_rate", 0)
        ),
        "offer_acceptance_rate": float(
            redrob.get("offer_acceptance_rate", 0)
        ),
        "verified_email": bool(redrob.get("verified_email", False)),
        "verified_phone": bool(redrob.get("verified_phone", False)),
        "linkedin_connected": bool(redrob.get("linkedin_connected", False)),
        "connection_count": int(redrob.get("connection_count", 0)),
        "search_appearance_30d": int(
            redrob.get("search_appearance_30d", 0)
        ),
        "saved_by_recruiters_30d": int(
            redrob.get("saved_by_recruiters_30d", 0)
        ),
        "profile_views_received_30d": int(
            redrob.get("profile_views_received_30d", 0)
        ),
        "assessment_scores": assessment_scores,
    }


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _append_if(parts: list[str], value: str | None) -> None:
    """Append *value* to *parts* if it is a non-empty string."""
    if value and isinstance(value, str) and value.strip():
        parts.append(value.strip())


_TIER_ORDER = {"tier 1": 1, "tier 2": 2, "tier 3": 3}


def _best_education_tier(tiers: list[str]) -> str:
    """Return the highest (numerically lowest) education tier, or ''."""
    ranked = [t for t in tiers if t in _TIER_ORDER]
    if not ranked:
        return ""
    return min(ranked, key=lambda t: _TIER_ORDER[t])
