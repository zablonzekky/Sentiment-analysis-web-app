"""Ingestion URL declarations."""

from django.urls import path

from .views import IngestionView

urlpatterns = [
    path("collect/", IngestionView.as_view(), name="collect"),
]
