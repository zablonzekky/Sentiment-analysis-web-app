"""Root URL configuration for the API."""

from __future__ import annotations

from django.contrib import admin
from django.http import JsonResponse, HttpRequest
from django.urls import path


def health_check(_: HttpRequest) -> JsonResponse:
    """Return a basic health status payload for local checks."""
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),
]
