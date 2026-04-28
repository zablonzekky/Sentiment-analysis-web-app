"""Facebook connector implementation placeholder."""

from .base import AbstractConnector


class FacebookConnector(AbstractConnector):
    """Stubbed facebook connector."""

    def fetch(self, query: str, limit: int = 20) -> list[dict[str, object]]:
        return [{"id": "facebook_1", "platform": "Facebook", "text": f"Sample facebook post for {query}"}][:limit]
