"""Sentiment URL declarations."""

from django.urls import path

from .views import AnalyseView

urlpatterns = [
    path("analyse/", AnalyseView.as_view(), name="analyse"),
]
