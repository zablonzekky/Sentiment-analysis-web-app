"""Ingestion serializers."""

from rest_framework import serializers


class IngestionRequestSerializer(serializers.Serializer):
    """Request payload for content ingestion."""

    query = serializers.CharField(max_length=255)
    limit = serializers.IntegerField(min_value=1, max_value=200, default=20)
    platforms = serializers.ListField(child=serializers.ChoiceField(choices=["Reddit", "Facebook"]), min_length=1)
