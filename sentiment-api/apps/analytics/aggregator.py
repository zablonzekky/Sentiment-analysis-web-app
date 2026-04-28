"""Sentiment aggregation helpers."""

from __future__ import annotations


def build_distribution(results: list[dict[str, object]]) -> list[dict[str, object]]:
    """Build sentiment distribution with counts and percentages."""
    total = len(results) or 1
    counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
    for item in results:
        label = str(item.get("sentiment", "Neutral"))
        counts[label] = counts.get(label, 0) + 1
    rows: list[dict[str, object]] = []
    for label in ["Positive", "Negative", "Neutral"]:
        rows.append({"sentiment": label, "count": counts[label], "percentage": round((counts[label] / total) * 100, 2)})
    rows.append({"sentiment": "Total", "count": len(results), "percentage": 100.0})
    return rows
