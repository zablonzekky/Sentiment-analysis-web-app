"""Generic utility helpers."""

from __future__ import annotations

import re


def clean_text(value: str) -> str:
    """Normalize text whitespace and trim edges."""
    return re.sub(r"\s+", " ", value).strip()
