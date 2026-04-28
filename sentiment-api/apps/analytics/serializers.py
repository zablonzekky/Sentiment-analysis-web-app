"""Analytics serializers for 5-section analyst output."""

from rest_framework import serializers


class IndividualPostAnalysisSerializer(serializers.Serializer):
    id = serializers.CharField()
    platform = serializers.CharField()
    text = serializers.CharField()
    sentiment = serializers.ChoiceField(choices=["Positive", "Negative", "Neutral"])
    confidence = serializers.FloatField(min_value=0, max_value=100)
    topic_category = serializers.CharField()
    reason = serializers.CharField()
    high_impact_flag = serializers.ChoiceField(choices=["Yes", "No"])


class DistributionRowSerializer(serializers.Serializer):
    sentiment = serializers.CharField()
    count = serializers.IntegerField(min_value=0)
    percentage = serializers.FloatField(min_value=0, max_value=100)


class ThemeSerializer(serializers.Serializer):
    theme = serializers.CharField()
    frequency = serializers.IntegerField(min_value=0)
    sentiment_lean = serializers.CharField()
    description = serializers.CharField()


class RiskSerializer(serializers.Serializer):
    description = serializers.CharField()
    urgency = serializers.ChoiceField(choices=["Critical", "High", "Medium", "Low"])
    recommended_response_action = serializers.CharField()


class OpportunitySerializer(serializers.Serializer):
    description = serializers.CharField()
    suggested_engagement_tactic = serializers.CharField()


class AnalyticsReportSerializer(serializers.Serializer):
    individual_post_analysis = IndividualPostAnalysisSerializer(many=True)
    sentiment_distribution = DistributionRowSerializer(many=True)
    key_public_themes = ThemeSerializer(many=True)
    risks = RiskSerializer(many=True)
    opportunities = OpportunitySerializer(many=True)
    executive_summary = serializers.CharField()
