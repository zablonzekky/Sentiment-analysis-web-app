"""PR risk and opportunity scoring helpers."""

from __future__ import annotations


def assess_risks(results: list[dict[str, object]]) -> list[dict[str, str]]:
    """Generate risk entries from negative sentiment volume."""
    negatives = sum(1 for item in results if item.get("sentiment") == "Negative")
    if negatives == 0:
        return []
    urgency = "High" if negatives >= 3 else "Medium"
    return [{
        "description": f"Detected {negatives} negative post(s) requiring monitoring.",
        "urgency": urgency,
        "recommended_response_action": "Prepare holding statement and respond to top concerns.",
    }]


def assess_opportunities(results: list[dict[str, object]]) -> list[dict[str, str]]:
    """Generate opportunities from positive sentiment volume."""
    positives = sum(1 for item in results if item.get("sentiment") == "Positive")
    if positives == 0:
        return []
    return [{
        "description": f"Detected {positives} positive post(s) suitable for amplification.",
        "suggested_engagement_tactic": "Highlight user testimonials in social campaign posts.",
    }]
