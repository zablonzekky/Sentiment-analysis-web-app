"""Ingestion orchestration service."""

from __future__ import annotations

from .connectors.facebook import FacebookConnector
from .connectors.reddit import RedditConnector


def ingest_posts(query: str, platforms: list[str], limit: int) -> list[dict[str, object]]:
    """Fetch posts from requested sources."""
    connectors = {
        "Reddit": RedditConnector(),
        "Facebook": FacebookConnector(),
    }
    posts: list[dict[str, object]] = []
    for platform in platforms:
        posts.extend(connectors[platform].fetch(query=query, limit=limit))
    return posts[:limit]
