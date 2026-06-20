"""
Experience & Career Quality Scorer
===================================

Multi-component scorer that evaluates:
1. **Experience Fit** — how well candidate years of experience match the
   JD's ideal range (bell-curve scoring).
2. **Career Quality** — a weighted composite of title relevance,
   production evidence, company quality, tenure stability, and recency.

These two signals are returned separately so the ranking aggregator
can weight them independently.

Usage:
    result = score_experience(candidate, jd_experience_range=(5.0, 9.0))
    # result == {'experience_fit': 0.95, 'career_quality': 0.72}
"""

import logging
import math
from typing import Any, Optional

logger = logging.getLogger(__name__)

# Import shared constants
try:
    from src.config import (
        CONSULTING_FIRMS,
        RELEVANT_TITLES,
        NON_RELEVANT_TITLES,
    )
except ImportError:
    # Fallback for standalone usage or testing
    from config import (  # type: ignore[no-redef]
        CONSULTING_FIRMS,
        RELEVANT_TITLES,
        NON_RELEVANT_TITLES,
    )

# ---------------------------------------------------------------------------
# Title relevance keywords (more granular than config for sub-scoring)
# ---------------------------------------------------------------------------
HIGHLY_RELEVANT_TITLE_KEYWORDS: list[str] = [
    "ai engineer", "ml engineer", "machine learning engineer",
    "data scientist", "nlp engineer", "search engineer",
    "research engineer", "applied scientist", "ranking engineer",
    "recommendation engineer", "retrieval engineer",
    "machine learning", "deep learning", "artificial intelligence",
    "ai/ml", "ai lead", "ml lead",
]

ADJACENT_TITLE_KEYWORDS: list[str] = [
    "software engineer", "backend engineer", "data engineer",
    "platform engineer", "full stack", "fullstack",
    "devops engineer", "infrastructure engineer", "sre",
    "site reliability", "analytics engineer",
    "solutions architect", "cloud engineer",
]

NON_RELEVANT_TITLE_KEYWORDS: list[str] = [
    "marketing manager", "hr manager", "human resources",
    "accountant", "graphic designer", "content writer",
    "sales executive", "customer support", "civil engineer",
    "mechanical engineer", "operations manager", "project manager",
    "business analyst", "product manager", "scrum master",
    "quality analyst", "qa lead", "manual tester",
    "recruiter", "talent acquisition",
]

# Production evidence keywords for description scanning
PRODUCTION_KEYWORDS: list[str] = [
    "production", "deployed", "shipped", "scale", "scaled",
    "pipeline", "real-time", "realtime", "latency",
    "users", "a/b test", "ab test", "a/b testing",
    "metrics", "monitoring", "sla", "uptime",
    "throughput", "availability", "load balancing",
    "ci/cd", "cicd", "kubernetes", "docker",
    "microservice", "api", "rest api", "grpc",
    "million", "billion", "concurrent",
]

# Career quality sub-score weights (must sum to 1.0)
CAREER_QUALITY_WEIGHTS: dict[str, float] = {
    "title_relevance": 0.35,
    "production_evidence": 0.25,
    "company_quality": 0.20,
    "tenure_stability": 0.10,
    "recency": 0.10,
}


def _score_experience_fit(
    years: float,
    jd_range: tuple[float, float],
) -> float:
    """
    Bell-curve score for experience fit.

    Peaks at 1.0 within the ideal range and drops off smoothly
    outside using a Gaussian with σ = 3.0.

    Args:
        years: Candidate's years of experience.
        jd_range: (min_years, max_years) from the JD.

    Returns:
        Float score in [0, 1].
    """
    ideal_mid = (jd_range[0] + jd_range[1]) / 2.0
    sigma = 3.0
    score = math.exp(-0.5 * ((years - ideal_mid) / sigma) ** 2)
    return max(0.0, min(1.0, score))


def _score_title_relevance(candidate: dict) -> float:
    """
    Score title relevance across current title and career history.

    Checks titles against highly-relevant, adjacent, and non-relevant
    keyword lists.  The best match across all career titles determines
    the score (we care about peak relevance, not just current title).

    Args:
        candidate: Candidate data dict.

    Returns:
        Float score in [0, 1].
    """
    titles_to_check: list[str] = []

    # Current title
    current = candidate.get("profile", {}).get("current_title", "")
    if current:
        titles_to_check.append(current.lower())

    # Career history titles
    for job in candidate.get("career_history", []):
        title = job.get("title", "")
        if title:
            titles_to_check.append(title.lower())

    if not titles_to_check:
        return 0.0

    best_score = 0.0

    for title in titles_to_check:
        # Check non-relevant first (hard negatives)
        is_non_relevant = any(kw in title for kw in NON_RELEVANT_TITLE_KEYWORDS)

        # Check highly relevant
        is_highly_relevant = any(kw in title for kw in HIGHLY_RELEVANT_TITLE_KEYWORDS)

        # Check adjacent
        is_adjacent = any(kw in title for kw in ADJACENT_TITLE_KEYWORDS)

        if is_highly_relevant:
            score = 1.0
        elif is_adjacent and not is_non_relevant:
            score = 0.5
        elif is_non_relevant:
            score = 0.0
        else:
            # Unknown title — give a neutral score
            score = 0.3

        best_score = max(best_score, score)

    return best_score


def _score_company_quality(candidate: dict) -> float:
    """
    Score company quality based on product vs consulting mix and
    company size diversity.

    Logic:
    - ALL career companies in CONSULTING_FIRMS → 0.1
    - Mix of consulting + product → 0.5
    - Mostly/all product companies → 0.8-1.0
    - Bonus for startup experience (small company sizes)

    Args:
        candidate: Candidate data dict.

    Returns:
        Float score in [0, 1].
    """
    career = candidate.get("career_history", [])
    if not career:
        return 0.3  # No career data → neutral

    consulting_count = 0
    product_count = 0
    has_startup = False

    startup_sizes = {"1-10", "11-50", "51-200"}

    for job in career:
        company = job.get("company", "").lower().strip()
        company_size = str(job.get("company_size", "")).strip()

        if any(cf in company for cf in CONSULTING_FIRMS):
            consulting_count += 1
        else:
            product_count += 1

        if company_size in startup_sizes:
            has_startup = True

    total = consulting_count + product_count
    if total == 0:
        return 0.3

    consulting_ratio = consulting_count / total

    if consulting_ratio >= 1.0:
        # ALL consulting → strong negative signal
        score = 0.1
    elif consulting_ratio >= 0.5:
        # Mostly consulting, some product
        score = 0.4
    elif consulting_ratio > 0:
        # Some consulting, mostly product
        score = 0.7
    else:
        # All product companies
        score = 0.85

    # Startup bonus (relevant for a Series A startup role)
    if has_startup:
        score = min(1.0, score + 0.15)

    return max(0.0, min(1.0, score))


def _score_production_evidence(candidate: dict) -> float:
    """
    Scan career history descriptions for production deployment keywords.

    More keyword matches (as a fraction of total descriptions) → higher score.

    Args:
        candidate: Candidate data dict.

    Returns:
        Float score in [0, 1].
    """
    career = candidate.get("career_history", [])
    descriptions = [
        job.get("description", "").lower()
        for job in career
        if job.get("description")
    ]

    if not descriptions:
        return 0.0

    total_matches = 0
    descriptions_with_evidence = 0

    for desc in descriptions:
        desc_matches = sum(1 for kw in PRODUCTION_KEYWORDS if kw in desc)
        if desc_matches > 0:
            descriptions_with_evidence += 1
        total_matches += desc_matches

    # Two components: breadth (% of descriptions with evidence)
    # and depth (total matches normalised)
    breadth = descriptions_with_evidence / len(descriptions)

    # Normalise depth: cap at ~10 matches for max score
    depth = min(1.0, total_matches / (len(descriptions) * 3))

    score = 0.6 * breadth + 0.4 * depth
    return max(0.0, min(1.0, score))


def _score_tenure_stability(candidate: dict) -> float:
    """
    Score career tenure stability to detect title-chasing patterns.

    Logic:
    - Calculate average tenure across all jobs
    - < 18 months avg with 3+ jobs → title-chasing penalty (0.2)
    - 18-30 months → moderate (0.6)
    - 30+ months → stable (1.0)

    Args:
        candidate: Candidate data dict.

    Returns:
        Float score in [0, 1].
    """
    career = candidate.get("career_history", [])

    tenures = [
        job.get("duration_months", 0)
        for job in career
        if job.get("duration_months") is not None and job.get("duration_months", 0) > 0
    ]

    if not tenures:
        return 0.5  # No data → neutral

    avg_tenure = sum(tenures) / len(tenures)
    num_jobs = len(tenures)

    if avg_tenure < 18 and num_jobs >= 3:
        # Title-chasing pattern detected
        return 0.2
    elif avg_tenure < 18:
        # Short tenure but few jobs — possibly early career
        return 0.4
    elif avg_tenure < 30:
        return 0.6
    else:
        return 1.0


def _score_recency(candidate: dict) -> float:
    """
    Score whether the most recent role is technically relevant.

    A recent non-technical management move is a negative signal for
    a hands-on IC role.

    Args:
        candidate: Candidate data dict.

    Returns:
        Float score in [0, 1].
    """
    current_title = candidate.get("profile", {}).get("current_title", "").lower()

    if not current_title:
        return 0.5  # No data → neutral

    # Check if current title is AI/ML related
    if any(kw in current_title for kw in HIGHLY_RELEVANT_TITLE_KEYWORDS):
        return 1.0

    # Check if adjacent (software engineering)
    if any(kw in current_title for kw in ADJACENT_TITLE_KEYWORDS):
        return 0.7

    # Check if non-technical management
    if any(kw in current_title for kw in NON_RELEVANT_TITLE_KEYWORDS):
        return 0.3

    # Check for pure management signals
    management_keywords = ["director", "vp", "vice president", "head of", "cto", "cio"]
    if any(kw in current_title for kw in management_keywords):
        # Management can be positive if it's engineering management
        if any(tech in current_title for tech in ["engineering", "ai", "ml", "data", "tech"]):
            return 0.6
        return 0.3

    return 0.5  # Unknown → neutral


def score_experience(
    candidate: dict,
    jd_experience_range: tuple[float, float] = (5.0, 9.0),
) -> dict[str, float]:
    """
    Compute multi-component experience and career quality scores.

    Args:
        candidate: Candidate data dict with keys: profile
                   (years_of_experience, current_title), career_history
                   (list of job dicts with company, title, duration_months,
                   description, company_size).
        jd_experience_range: Tuple of (min_years, max_years) from the JD.
                             Defaults to (5.0, 9.0).

    Returns:
        Dict with keys:
        - experience_fit: float in [0, 1] — bell-curve score for YoE
        - career_quality: float in [0, 1] — weighted composite of
          title relevance, production evidence, company quality,
          tenure stability, and recency
    """
    # --- Experience Fit ---
    years = candidate.get("profile", {}).get("years_of_experience", 0)
    try:
        years = float(years)
    except (TypeError, ValueError):
        years = 0.0
        logger.warning(
            "Invalid years_of_experience for candidate %s — defaulting to 0.",
            candidate.get("candidate_id", "unknown"),
        )

    experience_fit = _score_experience_fit(years, jd_experience_range)

    # --- Career Quality Sub-Scores ---
    title_relevance = _score_title_relevance(candidate)
    production_evidence = _score_production_evidence(candidate)
    company_quality = _score_company_quality(candidate)
    tenure_stability = _score_tenure_stability(candidate)
    recency = _score_recency(candidate)

    career_quality = (
        CAREER_QUALITY_WEIGHTS["title_relevance"] * title_relevance
        + CAREER_QUALITY_WEIGHTS["production_evidence"] * production_evidence
        + CAREER_QUALITY_WEIGHTS["company_quality"] * company_quality
        + CAREER_QUALITY_WEIGHTS["tenure_stability"] * tenure_stability
        + CAREER_QUALITY_WEIGHTS["recency"] * recency
    )

    career_quality = max(0.0, min(1.0, career_quality))

    logger.debug(
        "Experience scorer — candidate: %s, years: %.1f, exp_fit: %.3f, "
        "title: %.2f, production: %.2f, company: %.2f, tenure: %.2f, "
        "recency: %.2f → career_quality: %.3f",
        candidate.get("candidate_id", "unknown"),
        years,
        experience_fit,
        title_relevance,
        production_evidence,
        company_quality,
        tenure_stability,
        recency,
        career_quality,
    )

    return {
        "experience_fit": round(experience_fit, 4),
        "career_quality": round(career_quality, 4),
    }
