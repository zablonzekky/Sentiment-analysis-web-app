"""Ingestion API views."""

from __future__ import annotations

from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import IngestionRequestSerializer
from .services import ingest_posts


class IngestionView(APIView):
    """Run synchronous ingestion for selected platforms."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = IngestionRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        payload = serializer.validated_data
        posts = ingest_posts(payload["query"], payload["platforms"], payload["limit"])
        return Response({"posts": posts}, status=status.HTTP_200_OK)
