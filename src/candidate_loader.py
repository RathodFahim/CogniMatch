"""
Candidate data loader for JSONL files.

Streams candidates line-by-line to keep memory predictable and handles
encoding quirks and malformed records gracefully.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def load_candidates(filepath: str | Path) -> list[dict]:
    """Load candidate records from a JSONL file.

    Each line in the file is expected to be a self-contained JSON object
    conforming to the Redrob candidate schema.  Malformed or empty lines
    are logged and skipped — the loader never raises on bad data.

    Args:
        filepath: Path to the ``.jsonl`` file.

    Returns:
        A list of parsed candidate dictionaries.

    Raises:
        FileNotFoundError: If *filepath* does not exist.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"Candidate file not found: {filepath}")

    candidates: list[dict] = []
    skipped: int = 0

    logger.info("Loading candidates from %s …", filepath)

    # Try utf-8 first; fall back to utf-8-sig (handles BOM) then latin-1
    for encoding in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            with filepath.open("r", encoding=encoding) as fh:
                for line_no, raw_line in enumerate(fh, start=1):
                    line = raw_line.strip()
                    if not line:
                        continue
                    try:
                        record = json.loads(line)
                        candidates.append(record)
                    except json.JSONDecodeError as exc:
                        skipped += 1
                        if skipped <= 20:
                            logger.warning(
                                "Skipping malformed JSON on line %d: %s",
                                line_no,
                                exc,
                            )
            # If we get here the encoding worked — stop trying others.
            break
        except UnicodeDecodeError:
            logger.debug(
                "Encoding %s failed for %s, trying next …",
                encoding,
                filepath,
            )
            candidates.clear()
            skipped = 0
            continue
    else:
        # None of the encodings worked.
        logger.error(
            "Could not decode %s with any of the attempted encodings.", filepath
        )
        return []

    logger.info(
        "Loaded %d candidates (%d lines skipped) from %s",
        len(candidates),
        skipped,
        filepath,
    )

    return candidates
