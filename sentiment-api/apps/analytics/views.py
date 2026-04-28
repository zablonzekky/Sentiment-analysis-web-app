"""Analytics API views."""

from __future__ import annotations

from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .aggregator import build_distribution
from .pr_scoring import assess_opportunities, assess_risks
from .theme_detector import detect_themes


class AnalyticsReportView(APIView):
    """Generate report from analyzed post list."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        results = request.data.get("results", [])
        distribution = build_distribution(results)
        themes = detect_themes(results)
        risks = assess_risks(results)
        opportunities = assess_opportunities(results)
        summary = "Public mood is mixed; prioritize high-visibility concerns and amplify advocacy signals."
        return Response(
            {
                "individual_post_analysis": results,
                "sentiment_distribution": distribution,
                "key_public_themes": themes,
                "risks": risks,
                "opportunities": opportunities,
                "executive_summary": summary,
            },
            status=status.HTTP_200_OK,
        )
