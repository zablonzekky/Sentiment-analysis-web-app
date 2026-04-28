"""Utilities for loading persisted sentiment model artifacts and making predictions."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
from decouple import config


@dataclass(frozen=True)
class LoadedArtifacts:
    """Container for loaded model and vectorizer artifacts."""

    model: Any
    vectorizer: Any


def _resolve_artifact_paths() -> tuple[Path, Path]:
    """Resolve model artifact paths from environment configuration."""
    model_dir: Path = Path(config("ML_MODEL_DIR"))
    model_file: str = config("LOGISTIC_REGRESSION_MODEL_FILE", default="logistic_regression_model.pkl")
    vectorizer_file: str = config("VECTORIZER_FILE", default="vectorizer.pkl")
    return model_dir / model_file, model_dir / vectorizer_file


def load_artifacts() -> LoadedArtifacts:
    """Load model artifacts from configured file system locations."""
    model_path, vectorizer_path = _resolve_artifact_paths()

    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at: {model_path}")
    if not vectorizer_path.exists():
        raise FileNotFoundError(f"Vectorizer file not found at: {vectorizer_path}")

    model: Any = joblib.load(model_path)
    vectorizer: Any = joblib.load(vectorizer_path)
    return LoadedArtifacts(model=model, vectorizer=vectorizer)


def predict(text: str) -> dict[str, str | float]:
    """Predict sentiment label and confidence for input text."""
    if not text.strip():
        raise ValueError("Text input must not be empty.")

    artifacts: LoadedArtifacts = load_artifacts()
    vectorized_text = artifacts.vectorizer.transform([text])
    prediction = artifacts.model.predict(vectorized_text)[0]

    confidence: float = 0.0
    if hasattr(artifacts.model, "predict_proba"):
        confidence = float(max(artifacts.model.predict_proba(vectorized_text)[0]))

    return {
        "sentiment": str(prediction),
        "confidence": round(confidence, 4),
    }
