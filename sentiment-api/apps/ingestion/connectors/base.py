"""Base connector abstraction."""

from __future__ import annotations

from abc import ABC, abstractmethod


class AbstractConnector(ABC):
    """Contract for external social platform connector."""

    @abstractmethod
    def fetch(self, query: str, limit: int = 20) -> list[dict[str, object]]:
        """Fetch posts for a query string."""
