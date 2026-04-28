"""Sentiment domain models."""

from django.conf import settings
from django.db import models


class AnalysisRequest(models.Model):
    """Stores analysis request payload metadata."""

    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    organization = models.CharField(max_length=255)
    context = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class AnalysisResult(models.Model):
    """Stores result for each analyzed post."""

    request = models.ForeignKey(AnalysisRequest, related_name="results", on_delete=models.CASCADE)
    external_post_id = models.CharField(max_length=100)
    platform = models.CharField(max_length=50)
    text = models.TextField()
    sentiment = models.CharField(max_length=20)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
