"""
Hybrid scoring module for the Candidate Ranking Engine.

Combines six individual scoring dimensions into a single weighted score,
applies honeypot penalty, and returns the top-K ranked candidates ready
for reasoning generation and CSV output.
"""

import logging
from typing import Any

import numpy as np

from src.config import SCORE_WEIGHTS, TOP_K

logger = logging.getLogger(__name__)

# Score component names that participate in the weighted sum.
_COMPONENT_KEYS: list[str] = list(SCORE_WEIGHTS.keys())


def compute_hybrid_scores(
    candidates: list[dict[str, Any]],
    scores: dict[str, np.ndarray],
) -> list[dict[str, Any]]:
    """Combine individual score arrays into a final hybrid score and rank.

    Parameters
    ----------
    candidates:
        Full list of candidate dicts (length *N*).
    scores:
        Mapping from score component name to a 1-D ``np.ndarray`` of length
        *N*.  Must contain every key in ``SCORE_WEIGHTS`` **plus** an
        ``'is_honeypot'`` boolean array.

    Returns
    -------
    list[dict]
        Top-K candidates sorted by ``final_score`` descending (ties broken
        by ``candidate_id`` ascending).  Each dict contains:

        * ``candidate_id`` – original ID string
        * ``rank``         – 1-based rank (1 .. TOP_K)
        * ``score``        – weighted hybrid score (float)
        * ``score_breakdown`` – dict mapping each component to its raw score
        * ``candidate``    – the original candidate dict
    """
    n_candidates = len(candidates)
    logger.info(
        "Computing hybrid scores for %d candidates (top-%d output).",
        n_candidates,
        TOP_K,
    )

    # ------------------------------------------------------------------
    # 1. Validate inputs
    # ------------------------------------------------------------------
    for key in _COMPONENT_KEYS:
        if key not in scores:
            raise KeyError(f"Missing score component '{key}' in scores dict.")
        if len(scores[key]) != n_candidates:
            raise ValueError(
                f"Score array '{key}' length {len(scores[key])} != "
                f"candidate count {n_candidates}."
            )
    if "is_honeypot" not in scores:
        raise KeyError("Missing 'is_honeypot' array in scores dict.")

    is_honeypot: np.ndarray = scores["is_honeypot"].astype(bool)

    # ------------------------------------------------------------------
    # 2. Weighted sum
    # ------------------------------------------------------------------
    final_scores = np.zeros(n_candidates, dtype=np.float64)
    for key, weight in SCORE_WEIGHTS.items():
        final_scores += weight * scores[key].astype(np.float64)

    # ------------------------------------------------------------------
    # 3. Zero out honeypots
    # ------------------------------------------------------------------
    honeypot_count = int(is_honeypot.sum())
    if honeypot_count:
        logger.info("Zeroing %d honeypot candidates.", honeypot_count)
        final_scores[is_honeypot] = 0.0

    # ------------------------------------------------------------------
    # 4. Build sortable records  (negate score for ascending sort trick)
    # ------------------------------------------------------------------
    candidate_ids: list[str] = [
        str(c.get("candidate_id", c.get("id", f"unknown_{i}")))
        for i, c in enumerate(candidates)
    ]

    # Sort: primary key = final_score DESC, secondary = candidate_id ASC
    order = sorted(
        range(n_candidates),
        key=lambda i: (-final_scores[i], candidate_ids[i]),
    )

    # ------------------------------------------------------------------
    # 5. Take top-K and build output dicts
    # ------------------------------------------------------------------
    top_k = min(TOP_K, n_candidates)
    ranked: list[dict[str, Any]] = []
    for rank, idx in enumerate(order[:top_k], start=1):
        breakdown = {key: float(scores[key][idx]) for key in _COMPONENT_KEYS}
        ranked.append(
            {
                "candidate_id": candidate_ids[idx],
                "rank": rank,
                "score": float(final_scores[idx]),
                "score_breakdown": breakdown,
                "candidate": candidates[idx],
            }
        )

    logger.info(
        "Hybrid scoring complete. Top score=%.4f, 100th score=%.4f.",
        ranked[0]["score"] if ranked else 0.0,
        ranked[-1]["score"] if ranked else 0.0,
    )
    return ranked
