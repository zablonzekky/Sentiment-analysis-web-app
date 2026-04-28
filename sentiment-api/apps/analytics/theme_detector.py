"""Rule-based theme detection helper."""

from __future__ import annotations


def detect_themes(results: list[dict[str, object]]) -> list[dict[str, object]]:
    """Return simple theme breakdown from topic categories."""
    counts: dict[str, int] = {}
    for item in results:
        theme = str(item.get("topic_category", "General Discussion"))
        counts[theme] = counts.get(theme, 0) + 1
    return [
        {
            "theme": theme,
            "frequency": frequency,
            "sentiment_lean": "Mixed",
            "description": f"{frequency} post(s) discussed {theme.lower()}.",
        }
        for theme, frequency in counts.items()
    ]
