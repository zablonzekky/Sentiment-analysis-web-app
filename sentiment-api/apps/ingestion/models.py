"""Ingestion models."""

from django.db import models


class RawPost(models.Model):
    """Persisted raw social content."""

    external_id = models.CharField(max_length=100, unique=True)
    platform = models.CharField(max_length=50)
    text = models.TextField()
    fetched_at = models.DateTimeField(auto_now_add=True)
