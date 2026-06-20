"""
BM25 Keyword Scorer
====================

Uses the rank_bm25 library (BM25Okapi) to compute keyword-matching
scores between JD keywords and candidate profile texts.

BM25 complements TF-IDF by handling term saturation and document length
normalisation differently, providing a strong keyword-matching signal
that is more robust for varied-length candidate profiles.

Usage:
    scorer = BM25Scorer()
    scores = scorer.score_all(jd_keywords, candidate_texts)
    # scores is np.ndarray of shape (len(candidate_texts),) in [0, 1]
"""

import logging
import re
from typing import Optional

import numpy as np
from rank_bm25 import BM25Okapi

logger = logging.getLogger(__name__)


def _tokenize(text: str) -> list[str]:
    """
    Tokenize text for BM25: lowercase, split on non-alphanumeric
    characters, and filter tokens shorter than 2 characters.

    Args:
        text: Raw input text.

    Returns:
        List of cleaned tokens.
    """
    tokens = re.split(r"[^a-zA-Z0-9]+", text.lower())
    return [t for t in tokens if len(t) >= 2]


class BM25Scorer:
    """
    Computes BM25 keyword-matching scores for candidate texts
    against a set of JD keywords.

    Each call to ``score_all`` builds a fresh BM25Okapi index from
    the tokenised candidate texts and queries it with the JD keywords.
    Scores are normalised to [0, 1] by dividing by the maximum score
    (with a guard against division by zero).
    """

    def __init__(self) -> None:
        """Initialise the BM25 scorer (stateless)."""
        logger.info("BM25Scorer initialised.")

    def score_all(
        self,
        jd_keywords: list[str],
        candidate_texts: list[str],
    ) -> np.ndarray:
        """
        Score all candidates against JD keywords using BM25Okapi.

        Args:
            jd_keywords: List of keyword strings extracted from the JD
                         (e.g. ['python', 'embeddings', 'vector database']).
                         These are joined and tokenised to form the query.
            candidate_texts: List of candidate profile text strings.

        Returns:
            np.ndarray of shape ``(len(candidate_texts),)`` with scores
            normalised to [0, 1].
        """
        n_candidates = len(candidate_texts)
        if n_candidates == 0:
            logger.warning("score_all called with 0 candidates — returning empty array.")
            return np.array([], dtype=np.float64)

        if not jd_keywords:
            logger.warning("score_all called with empty jd_keywords — returning zeros.")
            return np.zeros(n_candidates, dtype=np.float64)

        # Tokenise all candidate texts
        logger.info("Tokenising %d candidate texts for BM25.", n_candidates)
        tokenised_corpus = [_tokenize(text) for text in candidate_texts]

        # Handle edge case: all documents are empty after tokenisation
        non_empty = sum(1 for tokens in tokenised_corpus if len(tokens) > 0)
        if non_empty == 0:
            logger.warning("All candidate texts are empty after tokenisation — returning zeros.")
            return np.zeros(n_candidates, dtype=np.float64)

        # Build BM25 index
        bm25 = BM25Okapi(tokenised_corpus)

        # Build query from JD keywords — join and tokenise
        query_text = " ".join(jd_keywords)
        query_tokens = _tokenize(query_text)

        if not query_tokens:
            logger.warning("JD keywords produced no valid tokens — returning zeros.")
            return np.zeros(n_candidates, dtype=np.float64)

        logger.info("Querying BM25 index with %d query tokens.", len(query_tokens))

        # Get raw BM25 scores
        raw_scores = bm25.get_scores(query_tokens)
        raw_scores = np.array(raw_scores, dtype=np.float64)

        # Normalise to [0, 1] — divide by max, guard against div-by-zero
        max_score = raw_scores.max()
        if max_score > 0:
            scores = raw_scores / max_score
        else:
            logger.warning("Max BM25 score is 0 — returning zeros.")
            scores = np.zeros(n_candidates, dtype=np.float64)

        scores = np.clip(scores, 0.0, 1.0)

        logger.info(
            "BM25 scores — min: %.4f, max: %.4f, mean: %.4f, median: %.4f",
            scores.min(),
            scores.max(),
            scores.mean(),
            np.median(scores),
        )

        return scores
