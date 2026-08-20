"""
Recommendations Storage Interface Protocol.
"""

from typing import Protocol

from findna.schemas.base import ArchetypeEnum
from findna.schemas.recommendations import ProductRecommendation, RecommendationsResponse


class RecommendationsStorage(Protocol):
    """Abstract interface for querying product recommendations."""

    async def get_recommendations_for_session(
        self, session_id: str
    ) -> RecommendationsResponse | None:
        """Retrieves stored product recommendations for a session."""
        ...

    async def save_recommendations(
        self,
        session_id: str,
        user_id: str,
        archetype: ArchetypeEnum,
        recommendations: list[ProductRecommendation],
    ) -> None:
        """Persists product recommendations for a session."""
        ...
