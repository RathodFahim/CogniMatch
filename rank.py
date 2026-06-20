#!/usr/bin/env python3
"""
Redrob Candidate Ranking Engine — CLI entry point.

Usage:
    python rank.py --candidates ./data/candidates.jsonl --out ./outputs/submission.csv
"""

import argparse
import logging
import sys

from src.pipeline import run_pipeline


def main() -> None:
    """Parse CLI arguments and run the full ranking pipeline."""
    parser = argparse.ArgumentParser(
        description="Redrob Candidate Ranking Engine — rank 100K candidates "
        "against a Senior AI Engineer JD and output a top-100 CSV.",
    )
    parser.add_argument(
        "--candidates",
        required=True,
        help="Path to candidates.jsonl (one JSON object per line).",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Output CSV path (e.g. ./outputs/submission.csv).",
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
    )

    try:
        result = run_pipeline(args.candidates, args.out)
        print(
            f"\nDone. Ranked {result['total_candidates']} candidates "
            f"in {result['processing_time']:.1f}s"
        )
    except Exception:
        logging.getLogger(__name__).exception("Pipeline failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()
