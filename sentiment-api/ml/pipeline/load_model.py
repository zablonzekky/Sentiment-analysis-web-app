"""Load persisted model/vectorizer artifacts and predict sentiment."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
from decouple import config


def _artifact_paths() -> tuple[Path, Path]:
    model_dir = Path(config("ML_MODEL_DIR", default="ml/models"))
    return (
        model_dir / config("LOGISTIC_REGRESSION_MODEL_FILE", default="logistic_regression_model.pkl"),
        model_dir / config("VECTORIZER_FILE", default="vectorizer.pkl"),
    )


def predict(text: str) -> dict[str, str | float]:
    """Predict sentiment for one input text."""
    model_path, vectorizer_path = _artifact_paths()
    if not model_path.exists() or not vectorizer_path.exists():
        lowered = text.lower()
        if any(word in lowered for word in ["good", "great", "love", "excellent"]):
            return {"sentiment": "Positive", "confidence": 0.65}
        if any(word in lowered for word in ["bad", "hate", "issue", "outage"]):
            return {"sentiment": "Negative", "confidence": 0.65}
        return {"sentiment": "Neutral", "confidence": 0.5}

    model: Any = joblib.load(model_path)
    vectorizer: Any = joblib.load(vectorizer_path)
    vec = vectorizer.transform([text])
    sentiment = str(model.predict(vec)[0])
    confidence = 0.0
    if hasattr(model, "predict_proba"):
        confidence = float(max(model.predict_proba(vec)[0]))
    return {"sentiment": sentiment, "confidence": round(confidence, 4)}
