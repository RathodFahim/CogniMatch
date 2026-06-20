"""
FastAPI application for the Candidate Ranking Engine.

Provides a lightweight HTTP interface for demo / sandbox usage.
Candidates are accepted in-memory (no file I/O) and scored through
the same pipeline components used by the CLI.

Start:
    uvicorn api.main:app --reload

Endpoints:
    POST /rank   — rank a small batch of candidates (≤ 100)
    GET  /health — liveness check
    GET  /stats  — engine metadata
"""

import logging
import time
from typing import Any

import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Scoring imports — same modules as the CLI pipeline
from src.honeypot_detector import is_honeypot
from src.feature_extractor import build_profile_text
from src.jd_profile import get_parsed_jd, get_jd_text
from src.tfidf_scorer import TfidfScorer
from src.bm25_scorer import BM25Scorer
from src.skill_matcher import score_skill_match
from src.experience_scorer import score_experience
from src.behavioral_scorer import score_behavioral
from src.hybrid_scorer import compute_hybrid_scores
from src.reasoning_generator import generate_all_reasonings
from src.config import SCORE_WEIGHTS, TOP_K

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# App & models
# ---------------------------------------------------------------------------

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Redrob Candidate Ranking Engine",
    description=(
        "Offline candidate ranking engine for Senior AI Engineer positions. "
        "Accepts a small batch of candidate profiles and returns scored, "
        "ranked results with reasoning."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RankRequest(BaseModel):
    """Request body for the /rank endpoint."""

    candidates: list[dict[str, Any]] = Field(
        ...,
        description="List of candidate profile dicts (max 100).",
        max_length=100,
    )
    top_n: int = Field(
        default=10,
        ge=1,
        le=100,
        description="Number of top candidates to return.",
    )


class RankedCandidate(BaseModel):
    """Single ranked candidate in the response."""

    candidate_id: str
    rank: int
    score: float
    reasoning: str
    score_breakdown: dict[str, float]


class RankResponse(BaseModel):
    """Response body for the /rank endpoint."""

    total_candidates: int
    results: list[RankedCandidate]
    processing_time_seconds: float


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/health", tags=["meta"])
async def health_check() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok"}


@app.get("/stats", tags=["meta"])
async def stats() -> dict[str, Any]:
    """Return engine metadata and scoring configuration."""
    return {
        "engine": "Redrob Candidate Ranking Engine",
        "version": "1.0.0",
        "top_k": TOP_K,
        "score_weights": SCORE_WEIGHTS,
        "scoring_components": list(SCORE_WEIGHTS.keys()),
        "max_batch_size": 100,
    }


@app.post("/rank", response_model=RankResponse, tags=["ranking"])
async def rank_candidates(request: RankRequest) -> RankResponse:
    """Score and rank a batch of candidates against the Senior AI Engineer JD.

    Accepts up to 100 candidate profiles in-memory and returns the top-N
    ranked candidates with scores and reasoning.
    """
    start = time.time()
    candidates = request.candidates
    top_n = min(request.top_n, len(candidates))
    n = len(candidates)

    if n == 0:
        raise HTTPException(status_code=400, detail="No candidates provided.")

    logger.info("API /rank called with %d candidates (top_n=%d).", n, top_n)

    try:
        # --- Feature extraction ---
        profile_texts = [build_profile_text(c) for c in candidates]
        jd_text = get_jd_text()
        parsed_jd = get_parsed_jd()
        jd_keywords = parsed_jd.get("keywords", jd_text.lower().split())

        # --- Individual scores ---
        honeypot_flags = np.array([is_honeypot(c) for c in candidates], dtype=bool)

        tfidf_scorer = TfidfScorer()
        tfidf_scores = tfidf_scorer.score_all(jd_text, profile_texts)

        bm25_scorer = BM25Scorer()
        bm25_scores = bm25_scorer.score_all(jd_keywords, profile_texts)

        skill_scores = np.array(
            [score_skill_match(c, parsed_jd.get("required_skills", []), parsed_jd.get("preferred_skills", [])) for c in candidates], dtype=np.float64
        )
        exp_results = [score_experience(c) for c in candidates]
        experience_scores = np.array([res.get("experience_fit", 0.0) for res in exp_results], dtype=np.float64)
        career_quality_scores = np.array([res.get("career_quality", 0.0) for res in exp_results], dtype=np.float64)

        behavioral_scores = np.array(
            [score_behavioral(c) for c in candidates], dtype=np.float64
        )

        scores_dict = {
            "tfidf_semantic": tfidf_scores,
            "skill_match": skill_scores,
            "experience_fit": experience_scores,
            "career_quality": career_quality_scores,
            "behavioral": behavioral_scores,
            "bm25_keyword": bm25_scores,
            "is_honeypot": honeypot_flags,
        }

        # --- Hybrid ranking ---
        ranked = compute_hybrid_scores(candidates, scores_dict)
        ranked = ranked[:top_n]

        # --- Reasoning ---
        reasonings = generate_all_reasonings(ranked)

        # --- Build response ---
        results = [
            RankedCandidate(
                candidate_id=rc["candidate_id"],
                rank=rc["rank"],
                score=round(rc["score"], 4),
                reasoning=reasoning,
                score_breakdown={
                    k: round(v, 4) for k, v in rc["score_breakdown"].items()
                },
            )
            for rc, reasoning in zip(ranked, reasonings)
        ]

        elapsed = time.time() - start
        logger.info("API /rank completed in %.2fs.", elapsed)

        return RankResponse(
            total_candidates=n,
            results=results,
            processing_time_seconds=round(elapsed, 3),
        )

    except Exception as exc:
        logger.exception("Ranking failed.")
        raise HTTPException(
            status_code=500,
            detail=f"Internal ranking error: {exc}",
        ) from exc
