"""
Output writer for the Candidate Ranking Engine.

Writes the final submission CSV (exactly 100 rows: candidate_id, rank,
score, reasoning) and provides a post-write validator.
"""

import csv
import logging
from pathlib import Path
from typing import Any

from src.config import TOP_K

logger = logging.getLogger(__name__)


def write_submission_csv(
    ranked_candidates: list[dict[str, Any]],
    reasonings: list[str],
    output_path: str,
) -> None:
    """Write the top-K ranked candidates to the submission CSV.

    Parameters
    ----------
    ranked_candidates:
        Ordered list of dicts from ``compute_hybrid_scores`` (length TOP_K).
    reasonings:
        Parallel list of reasoning strings.
    output_path:
        Destination CSV path.

    Raises
    ------
    ValueError
        If the input lists are not exactly ``TOP_K`` items.
    """
    if len(ranked_candidates) != TOP_K:
        raise ValueError(
            f"Expected exactly {TOP_K} ranked candidates, "
            f"got {len(ranked_candidates)}."
        )
    if len(reasonings) != TOP_K:
        raise ValueError(
            f"Expected exactly {TOP_K} reasonings, got {len(reasonings)}."
        )

    # ------------------------------------------------------------------
    # Build rows and enforce non-increasing scores
    # ------------------------------------------------------------------
    rows: list[dict[str, Any]] = []
    prev_score: float | None = None

    for rc, reasoning in zip(ranked_candidates, reasonings):
        score = round(rc["score"], 4)

        # Enforce monotonicity: if current score > previous, clamp it.
        if prev_score is not None and score > prev_score:
            logger.warning(
                "Score monotonicity violation at rank %d (%.4f > %.4f). "
                "Clamping to previous.",
                rc["rank"],
                score,
                prev_score,
            )
            score = prev_score

        rows.append(
            {
                "candidate_id": rc["candidate_id"],
                "rank": rc["rank"],
                "score": f"{score:.4f}",
                "reasoning": reasoning,
            }
        )
        prev_score = score

    # ------------------------------------------------------------------
    # Write CSV
    # ------------------------------------------------------------------
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["candidate_id", "rank", "score", "reasoning"],
            quoting=csv.QUOTE_NONNUMERIC,
        )
        writer.writeheader()
        writer.writerows(rows)

    logger.info("Submission CSV written to %s (%d rows).", out, len(rows))


def validate_submission(csv_path: str) -> list[str]:
    """Run basic sanity checks on a submission CSV.

    Parameters
    ----------
    csv_path:
        Path to the CSV file to validate.

    Returns
    -------
    list[str]
        List of error strings.  Empty means the file passes all checks.
    """
    errors: list[str] = []
    path = Path(csv_path)

    if not path.exists():
        errors.append(f"File not found: {csv_path}")
        return errors

    with path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)

        # --- Header check ---
        expected_cols = {"candidate_id", "rank", "score", "reasoning"}
        if reader.fieldnames is None:
            errors.append("CSV has no header row.")
            return errors
        actual_cols = set(reader.fieldnames)
        if actual_cols != expected_cols:
            errors.append(
                f"Column mismatch. Expected {expected_cols}, got {actual_cols}."
            )

        rows = list(reader)

    # --- Row count ---
    if len(rows) != TOP_K:
        errors.append(f"Expected {TOP_K} data rows, found {len(rows)}.")

    # --- Unique ranks 1..TOP_K ---
    ranks = []
    for r in rows:
        try:
            ranks.append(int(r["rank"]))
        except (KeyError, ValueError):
            errors.append(f"Invalid rank value: {r.get('rank')}")
    if sorted(ranks) != list(range(1, TOP_K + 1)):
        errors.append(
            f"Ranks should be 1..{TOP_K} (found {len(set(ranks))} unique)."
        )

    # --- Unique candidate IDs ---
    ids = [r.get("candidate_id", "") for r in rows]
    if len(set(ids)) != len(ids):
        errors.append("Duplicate candidate_id values found.")

    # --- Non-increasing scores ---
    scores: list[float] = []
    for r in rows:
        try:
            scores.append(float(r["score"]))
        except (KeyError, ValueError):
            errors.append(f"Invalid score value: {r.get('score')}")
    for i in range(1, len(scores)):
        if scores[i] > scores[i - 1]:
            errors.append(
                f"Score at rank {i + 1} ({scores[i]:.4f}) > rank {i} "
                f"({scores[i - 1]:.4f}). Scores must be non-increasing."
            )
            break  # One violation is enough to flag

    if errors:
        logger.warning("Validation found %d issue(s).", len(errors))
        for e in errors:
            logger.warning("  • %s", e)
    else:
        logger.info("Submission validation passed ✓")

    return errors
