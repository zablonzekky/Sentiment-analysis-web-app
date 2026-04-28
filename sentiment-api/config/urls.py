"""Root URL configuration."""

from __future__ import annotations

from django.contrib import admin
from django.http import HttpRequest, JsonResponse
from django.urls import include, path


def health(_: HttpRequest) -> JsonResponse:
    """Health endpoint for liveness checks."""
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health),
    path("api/accounts/", include("apps.accounts.urls")),
    path("api/sentiment/", include("apps.sentiment.urls")),
    path("api/ingestion/", include("apps.ingestion.urls")),
    path("api/analytics/", include("apps.analytics.urls")),
]
