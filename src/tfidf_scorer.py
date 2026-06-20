"""
TF-IDF Semantic Scorer
======================

Pure Python implementation of TF-IDF Cosine Similarity to avoid sklearn/scipy
DLL loading issues on restricted environments.

Usage:
    scorer = TfidfScorer()
    scores = scorer.score_all(jd_text, candidate_texts)
"""

import logging
import math
import re
from collections import Counter
import numpy as np

logger = logging.getLogger(__name__)


class TfidfScorer:
    def __init__(self, **kwargs) -> None:
        logger.info("TfidfScorer initialised (Pure Python version)")

    def _tokenize(self, text: str) -> list[str]:
        return [w for w in re.split(r'\W+', text.lower()) if len(w) > 1]

    def score_all(
        self,
        jd_text: str,
        candidate_texts: list[str],
    ) -> np.ndarray:
        n_candidates = len(candidate_texts)
        if n_candidates == 0:
            logger.warning("score_all called with 0 candidates")
            return np.array([], dtype=np.float64)

        logger.info("Computing TF-IDF on corpus of %d documents.", len(candidate_texts) + 1)

        jd_tokens = self._tokenize(jd_text)
        cand_tokens_list = [self._tokenize(t) for t in candidate_texts]

        # Get unique terms from JD only (we only care about similarity to JD)
        jd_counts = Counter(jd_tokens)
        
        # Calculate document frequency (df) for JD terms
        df = Counter()
        for cand_tokens in cand_tokens_list:
            unique_cand = set(cand_tokens)
            for t in jd_counts.keys():
                if t in unique_cand:
                    df[t] += 1

        # Calculate IDF using smooth inverse document frequency
        N = n_candidates + 1
        idf = {t: math.log((N + 1) / (df[t] + 1)) + 1 for t in jd_counts.keys()}

        # Calculate JD vector (sublinear TF)
        jd_vec = {t: (1 + math.log(jd_counts[t])) * idf[t] for t in jd_counts.keys()}
        jd_norm = math.sqrt(sum(v**2 for v in jd_vec.values()))

        scores = np.zeros(n_candidates, dtype=np.float64)
        if jd_norm == 0:
            return scores

        for i, cand_tokens in enumerate(cand_tokens_list):
            c_counts = Counter(cand_tokens)
            dot = 0.0
            c_norm_sq = 0.0
            
            for t, count in c_counts.items():
                if count > 0:
                    tf = 1 + math.log(count)
                    term_idf = idf.get(t, math.log((N+1)/1)+1)
                    val = tf * term_idf
                    c_norm_sq += val**2
                    if t in jd_vec:
                        dot += jd_vec[t] * val
                        
            c_norm = math.sqrt(c_norm_sq) if c_norm_sq > 0 else 1.0
            scores[i] = dot / (jd_norm * c_norm)

        scores = np.clip(scores, 0.0, 1.0)
        logger.info(
            "TF-IDF scores — min: %.4f, max: %.4f, mean: %.4f",
            scores.min(),
            scores.max(),
            scores.mean(),
        )
        return scores
