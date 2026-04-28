"""Sentiment domain services."""

from __future__ import annotations

from typing import Any

from ml.pipeline.load_model import predict


def classify_post_text(text: str) -> dict[str, Any]:
    """Classify sentiment for a single text payload."""
    output: dict[str, Any] = predict(text)
    sentiment: str = str(output.get("sentiment", "Neutral"))
    return {
        "sentiment": sentiment,
        "confidence": float(output.get("confidence", 0.5)),
        "topic_category": "General Discussion",
        "reason": "Predicted via logistic-regression pipeline.",
    }
