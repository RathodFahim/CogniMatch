"""
Configuration constants for the Candidate Ranking Engine.

All tunable hyperparameters, weights, and reference data used across
the scoring pipeline are centralised here for easy experimentation.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

# ---------------------------------------------------------------------------
# Scoring weights  (must sum to 1.0)
# ---------------------------------------------------------------------------
SCORE_WEIGHTS: dict[str, float] = {
    "tfidf_semantic": 0.20,
    "skill_match":    0.25,
    "experience_fit": 0.20,
    "career_quality": 0.15,
    "behavioral":     0.10,
    "bm25_keyword":   0.10,
}

# Quick sanity assertion
assert abs(sum(SCORE_WEIGHTS.values()) - 1.0) < 1e-6, (
    f"SCORE_WEIGHTS must sum to 1.0, got {sum(SCORE_WEIGHTS.values())}"
)

# ---------------------------------------------------------------------------
# Top-K output
# ---------------------------------------------------------------------------
TOP_K: int = 100

# ---------------------------------------------------------------------------
# Experience fit parameters (years)
# ---------------------------------------------------------------------------
IDEAL_EXPERIENCE_MIN: float = 5.0
IDEAL_EXPERIENCE_MAX: float = 9.0
IDEAL_EXPERIENCE_MID: float = 7.0

# ---------------------------------------------------------------------------
# Anti-pattern: consulting-only career firms (lowercased)
# ---------------------------------------------------------------------------
CONSULTING_FIRMS: set[str] = {
    "tcs",
    "tata consultancy services",
    "infosys",
    "wipro",
    "accenture",
    "cognizant",
    "capgemini",
    "hcl",
    "hcl technologies",
    "tech mahindra",
    "mindtree",
    "mphasis",
    "l&t infotech",
    "lti",
    "ltimindtree",
    "deloitte",
    "ey",
    "ernst & young",
    "pwc",
    "kpmg",
}

# ---------------------------------------------------------------------------
# Location & country preferences
# ---------------------------------------------------------------------------
PREFERRED_LOCATIONS: set[str] = {
    "pune",
    "noida",
    "hyderabad",
    "mumbai",
    "delhi",
    "delhi ncr",
    "gurugram",
    "gurgaon",
    "bangalore",
    "bengaluru",
    "chennai",
    "kolkata",
}

PREFERRED_COUNTRIES: set[str] = {
    "india",
}

# ---------------------------------------------------------------------------
# Title relevance lists (lowercased for comparison)
# ---------------------------------------------------------------------------
RELEVANT_TITLES: list[str] = [
    "ai engineer",
    "senior ai engineer",
    "staff ai engineer",
    "principal ai engineer",
    "lead ai engineer",
    "machine learning engineer",
    "senior machine learning engineer",
    "staff machine learning engineer",
    "ml engineer",
    "senior ml engineer",
    "data scientist",
    "senior data scientist",
    "lead data scientist",
    "applied scientist",
    "senior applied scientist",
    "research engineer",
    "senior research engineer",
    "nlp engineer",
    "senior nlp engineer",
    "deep learning engineer",
    "senior deep learning engineer",
    "mlops engineer",
    "senior mlops engineer",
    "ai/ml engineer",
    "software engineer - machine learning",
    "software engineer - ai",
    "backend engineer",
    "senior backend engineer",
    "senior software engineer",
    "staff software engineer",
    "principal engineer",
    "data engineer",
    "senior data engineer",
    "ir engineer",
    "information retrieval engineer",
    "search engineer",
    "ranking engineer",
    "recommendation engineer",
    "platform engineer",
]

NON_RELEVANT_TITLES: list[str] = [
    "marketing manager",
    "hr manager",
    "accountant",
    "graphic designer",
    "content writer",
    "sales executive",
    "customer support",
    "civil engineer",
    "mechanical engineer",
    "operations manager",
]
