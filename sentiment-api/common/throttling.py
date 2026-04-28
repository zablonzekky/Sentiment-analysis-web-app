"""Shared throttling classes."""

from rest_framework.throttling import UserRateThrottle


class AnalysisBurstThrottle(UserRateThrottle):
    """Stricter throttle for analysis endpoints."""

    scope = "analysis_burst"
