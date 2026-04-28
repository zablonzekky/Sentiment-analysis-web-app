"""Text preprocessing utilities."""

from __future__ import annotations

import re


def normalize_text(text: str) -> str:
    """Normalize text for model ingestion."""
    return re.sub(r"\s+", " ", text.lower()).strip()
