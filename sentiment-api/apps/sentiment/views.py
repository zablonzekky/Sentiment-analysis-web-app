"""Sentiment API views."""

from __future__ import annotations

from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import AnalyseRequestSerializer
from .services import classify_post_text


class AnalyseView(APIView):
    """Analyze batched social posts."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = AnalyseRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        payload = serializer.validated_data
        results: list[dict[str, object]] = []
        for post in payload["posts"]:
            classification = classify_post_text(post["text"])
            results.append({"id": post["id"], **classification})
        return Response({"organization": payload["organization"], "results": results}, status=status.HTTP_200_OK)
