"""Reddit connector implementation placeholder."""

from .base import AbstractConnector


class RedditConnector(AbstractConnector):
    """Stubbed reddit connector."""

    def fetch(self, query: str, limit: int = 20) -> list[dict[str, object]]:
        return [{"id": "reddit_1", "platform": "Reddit", "text": f"Sample reddit post for {query}"}][:limit]
