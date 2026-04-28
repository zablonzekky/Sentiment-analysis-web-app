"""Analytics domain models."""

from django.db import models


class Theme(models.Model):
    """Detected theme summary record."""

    label = models.CharField(max_length=120)
    frequency = models.PositiveIntegerField(default=0)


class PRRisk(models.Model):
    """Stored PR risk assessment entry."""

    description = models.TextField()
    urgency = models.CharField(max_length=20)


class ExecSummary(models.Model):
    """Executive summary snapshot."""

    overview = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
