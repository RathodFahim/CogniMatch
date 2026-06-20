"""
Main orchestration pipeline for the Candidate Ranking Engine.

Coordinates data loading, scoring across six dimensions, hybrid aggregation,
reasoning generation, and CSV output.  Each step is timed and logged.
"""

import logging
import time
from typing import Any

import numpy as np

from src.candidate_loader import load_candidates
from src.honeypot_detector import is_honeypot
from src.feature_extractor import build_profile_text, extract_structured_features
from src.jd_profile import get_parsed_jd, get_jd_text
from src.tfidf_scorer import TfidfScorer
from src.bm25_scorer import BM25Scorer
from src.skill_matcher import score_skill_match
from src.experience_scorer import score_experience
from src.behavioral_scorer import score_behavioral
from src.hybrid_scorer import compute_hybrid_scores
from src.reasoning_generator import generate_all_reasonings
from src.output_writer import write_submission_csv, validate_submission
from src.config import TOP_K

logger = logging.getLogger(__name__)


def _step_timer(step_name: str):
    """Context-manager–style helper that logs elapsed time for a step."""

    class _Timer:
        def __init__(self) -> None:
            self.elapsed: float = 0.0

        def __enter__(self):
            self._start = time.time()
            logger.info("▶ Starting step: %s", step_name)
            return self

        def __exit__(self, *_exc: Any):
            self.elapsed = time.time() - self._start
            logger.info(
                "✓ Completed step: %s (%.2fs)", step_name, self.elapsed
            )

    return _Timer()


def run_pipeline(candidates_path: str, output_path: str) -> dict[str, Any]:
    """Execute the full ranking pipeline end-to-end.

    Parameters
    ----------
    candidates_path:
        Path to candidates JSONL file.
    output_path:
        Destination path for the submission CSV.

    Returns
    -------
    dict
        Summary with keys ``total_candidates``, ``processing_time``, and
        ``top_10_preview``.
    """
    pipeline_start = time.time()
    step_times: dict[str, float] = {}

    # ------------------------------------------------------------------
    # 1. Load candidates
    # ------------------------------------------------------------------
    with _step_timer("load_candidates") as t:
        candidates: list[dict] = load_candidates(candidates_path)
    step_times["load_candidates"] = t.elapsed
    n = len(candidates)
    logger.info("Loaded %d candidates.", n)

    # ------------------------------------------------------------------
    # 2. Honeypot detection
    # ------------------------------------------------------------------
    with _step_timer("honeypot_detection") as t:
        try:
            from rich.progress import track  # type: ignore[import-untyped]

            honeypot_flags = np.array(
                [is_honeypot(c) for c in track(candidates, description="Honeypot detection")],
                dtype=bool,
            )
        except ImportError:
            honeypot_flags = np.array(
                [is_honeypot(c) for c in candidates], dtype=bool
            )
    step_times["honeypot_detection"] = t.elapsed
    logger.info("Honeypots detected: %d / %d", int(honeypot_flags.sum()), n)

    # ------------------------------------------------------------------
    # 3. Build profile texts
    # ------------------------------------------------------------------
    with _step_timer("build_profile_texts") as t:
        try:
            from rich.progress import track

            profile_texts: list[str] = [
                build_profile_text(c)
                for c in track(candidates, description="Building profiles")
            ]
        except ImportError:
            profile_texts = [build_profile_text(c) for c in candidates]
    step_times["build_profile_texts"] = t.elapsed

    # ------------------------------------------------------------------
    # 4. JD text & parsed JD
    # ------------------------------------------------------------------
    with _step_timer("jd_profile") as t:
        jd_text: str = get_jd_text()
        parsed_jd: dict = get_parsed_jd()
    step_times["jd_profile"] = t.elapsed

    jd_keywords: list[str] = parsed_jd.get("keywords", [])
    if not jd_keywords:
        # Fallback: split JD text into rough keywords
        jd_keywords = jd_text.lower().split()

    # ------------------------------------------------------------------
    # 5. TF-IDF semantic scores
    # ------------------------------------------------------------------
    with _step_timer("tfidf_scoring") as t:
        tfidf_scorer = TfidfScorer()
        tfidf_scores: np.ndarray = tfidf_scorer.score_all(jd_text, profile_texts)
    step_times["tfidf_scoring"] = t.elapsed

    # ------------------------------------------------------------------
    # 6. BM25 keyword scores
    # ------------------------------------------------------------------
    with _step_timer("bm25_scoring") as t:
        bm25_scorer = BM25Scorer()
        bm25_scores: np.ndarray = bm25_scorer.score_all(jd_keywords, profile_texts)
    step_times["bm25_scoring"] = t.elapsed

    # ------------------------------------------------------------------
    # 7. Skill match scores
    # ------------------------------------------------------------------
    with _step_timer("skill_matching") as t:
        try:
            from rich.progress import track

            skill_scores = np.array(
                [
                    score_skill_match(c, parsed_jd.get("required_skills", []), parsed_jd.get("preferred_skills", []))
                    for c in track(candidates, description="Skill matching")
                ],
                dtype=np.float64,
            )
        except ImportError:
            skill_scores = np.array(
                [score_skill_match(c, parsed_jd.get("required_skills", []), parsed_jd.get("preferred_skills", [])) for c in candidates],
                dtype=np.float64,
            )
    step_times["skill_matching"] = t.elapsed

    # ------------------------------------------------------------------
    # ------------------------------------------------------------------
    # 8 & 10. Experience & Career Quality scores
    # ------------------------------------------------------------------
    with _step_timer("experience_scoring") as t:
        try:
            from rich.progress import track

            exp_results = [
                score_experience(c)
                for c in track(candidates, description="Experience scoring")
            ]
        except ImportError:
            exp_results = [score_experience(c) for c in candidates]
            
        experience_scores = np.array([res.get("experience_fit", 0.0) for res in exp_results], dtype=np.float64)
        career_quality_scores = np.array([res.get("career_quality", 0.0) for res in exp_results], dtype=np.float64)
    step_times["experience_scoring"] = t.elapsed
    step_times["career_quality_proxy"] = t.elapsed

    # ------------------------------------------------------------------
    # 9. Behavioural scores
    # ------------------------------------------------------------------
    with _step_timer("behavioral_scoring") as t:
        try:
            from rich.progress import track

            behavioral_scores = np.array(
                [
                    score_behavioral(c)
                    for c in track(candidates, description="Behavioral scoring")
                ],
                dtype=np.float64,
            )
        except ImportError:
            behavioral_scores = np.array(
                [score_behavioral(c) for c in candidates], dtype=np.float64
            )
    step_times["behavioral_scoring"] = t.elapsed

    # ------------------------------------------------------------------
    # 11. Pack scores & compute hybrid
    # ------------------------------------------------------------------
    with _step_timer("hybrid_scoring") as t:
        scores_dict: dict[str, np.ndarray] = {
            "tfidf_semantic": tfidf_scores,
            "skill_match": skill_scores,
            "experience_fit": experience_scores,
            "career_quality": career_quality_scores,
            "behavioral": behavioral_scores,
            "bm25_keyword": bm25_scores,
            "is_honeypot": honeypot_flags,
        }
        ranked = compute_hybrid_scores(candidates, scores_dict)
    step_times["hybrid_scoring"] = t.elapsed

    # ------------------------------------------------------------------
    # 12. Generate reasonings
    # ------------------------------------------------------------------
    with _step_timer("reasoning_generation") as t:
        reasonings = generate_all_reasonings(ranked)
    step_times["reasoning_generation"] = t.elapsed

    # ------------------------------------------------------------------
    # 13. Write CSV
    # ------------------------------------------------------------------
    with _step_timer("write_csv") as t:
        write_submission_csv(ranked, reasonings, output_path)
    step_times["write_csv"] = t.elapsed

    # ------------------------------------------------------------------
    # 14. Validate
    # ------------------------------------------------------------------
    with _step_timer("validation") as t:
        issues = validate_submission(output_path)
    step_times["validation"] = t.elapsed

    if issues:
        logger.warning("Submission validation issues: %s", issues)
    else:
        logger.info("Submission validated successfully.")

    # ------------------------------------------------------------------
    # 15. Print top-10 preview (Rich table)
    # ------------------------------------------------------------------
    top_10_preview = _print_top_10(ranked[:10], reasonings[:10])

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    processing_time = time.time() - pipeline_start
    logger.info("Pipeline finished in %.2fs.", processing_time)
    logger.info("Step timings: %s", step_times)

    return {
        "total_candidates": n,
        "processing_time": processing_time,
        "top_10_preview": top_10_preview,
        "step_times": step_times,
        "validation_issues": issues,
    }


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _career_quality_proxy(candidate: dict) -> float:
    """Compute a lightweight career-quality score ∈ [0, 1].

    Heuristic: counts relevant signals such as number of companies,
    years of experience, and title seniority.
    """
    score = 0.0
    weights_total = 0.0

    # Years of experience contribution
    yoe = None
    for key in ("years_of_experience", "total_experience", "experience_years"):
        val = candidate.get(key)
        if val is not None:
            try:
                yoe = float(val)
                break
            except (ValueError, TypeError):
                continue

    if yoe is not None:
        # Bell curve centred on 7 years
        from math import exp as math_exp

        yoe_score = math_exp(-0.5 * ((yoe - 7.0) / 3.0) ** 2)
        score += 0.4 * yoe_score
        weights_total += 0.4

    # Number of companies / roles
    exp = candidate.get("experience") or candidate.get("work_experience") or []
    if isinstance(exp, list) and exp:
        n_roles = len(exp)
        # 2-4 roles is ideal, penalise extremes
        role_score = 1.0 if 2 <= n_roles <= 4 else max(0.0, 1.0 - abs(n_roles - 3) * 0.15)
        score += 0.3 * role_score
        weights_total += 0.3

    # Title seniority
    title = str(
        candidate.get("current_title") or candidate.get("title") or ""
    ).lower()
    seniority_keywords = {"senior", "staff", "principal", "lead", "head", "director"}
    if any(kw in title for kw in seniority_keywords):
        score += 0.3 * 1.0
        weights_total += 0.3
    else:
        score += 0.3 * 0.4
        weights_total += 0.3

    return score / weights_total if weights_total > 0 else 0.3


def _print_top_10(
    ranked: list[dict], reasonings: list[str]
) -> list[dict[str, Any]]:
    """Print a Rich table of the top-10 results and return a preview list."""
    preview: list[dict[str, Any]] = []
    for rc, reasoning in zip(ranked, reasonings):
        preview.append(
            {
                "rank": rc["rank"],
                "candidate_id": rc["candidate_id"],
                "score": round(rc["score"], 4),
                "reasoning": reasoning[:120],
            }
        )

    try:
        from rich.console import Console
        from rich.table import Table

        table = Table(title="Top-10 Candidates", show_lines=True)
        table.add_column("Rank", justify="right", style="bold cyan", width=5)
        table.add_column("Candidate ID", style="white", width=20)
        table.add_column("Score", justify="right", style="bold green", width=8)
        table.add_column("Reasoning", style="dim", width=80)

        for p in preview:
            table.add_row(
                str(p["rank"]),
                p["candidate_id"],
                f"{p['score']:.4f}",
                p["reasoning"],
            )

        Console().print(table)
    except ImportError:
        # Fallback plain printing
        print("\n--- Top-10 Candidates ---")
        for p in preview:
            print(
                f"  #{p['rank']:>3d}  {p['candidate_id']:<20s}  "
                f"{p['score']:.4f}  {p['reasoning']}"
            )
        print()

    return preview
