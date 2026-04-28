"""Sentiment serializers."""

from rest_framework import serializers


class PostInputSerializer(serializers.Serializer):
    """Input post serializer."""

    id = serializers.CharField(max_length=100)
    platform = serializers.CharField(max_length=50)
    text = serializers.CharField()
    metadata = serializers.DictField(required=False)


class AnalyseRequestSerializer(serializers.Serializer):
    """Batch analyse request serializer."""

    organization = serializers.CharField(max_length=255)
    context = serializers.CharField(required=False, allow_blank=True)
    posts = PostInputSerializer(many=True)


class AnalyseResultSerializer(serializers.Serializer):
    """Single analyze result schema."""

    id = serializers.CharField()
    sentiment = serializers.ChoiceField(choices=["Positive", "Negative", "Neutral"])
    confidence = serializers.FloatField()
    topic_category = serializers.CharField()
    reason = serializers.CharField()
