"""Celery tasks for ingestion."""

from __future__ import annotations

from celery import shared_task

from .services import ingest_posts


@shared_task
def run_ingestion(query: str, platforms: list[str], limit: int = 20) -> list[dict[str, object]]:
    """Execute ingestion asynchronously."""
    return ingest_posts(query=query, platforms=platforms, limit=limit)
