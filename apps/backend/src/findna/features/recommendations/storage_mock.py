"""
In-Memory Mock Storage for Recommendations Feature (Unit Testing).
"""

from findna.features.recommendations.storage import RecommendationsStorage
from findna.schemas.base import ArchetypeEnum
from findna.schemas.recommendations import ProductRecommendation, RecommendationsResponse


class InMemoryRecommendationsStorage(RecommendationsStorage):
    """In-memory test double for recommendations storage."""

    def __init__(self, data: dict[str, RecommendationsResponse] | None = None) -> None:
        self.data: dict[str, RecommendationsResponse] = data or {}

    async def get_recommendations_for_session(
        self, session_id: str
    ) -> RecommendationsResponse | None:
        return self.data.get(session_id)

    async def save_recommendations(
        self,
        session_id: str,
        user_id: str,
        archetype: ArchetypeEnum,
        recommendations: list[ProductRecommendation],
    ) -> None:
        self.data[session_id] = RecommendationsResponse(
            session_id=session_id,
            user_id=user_id,
            archetype=archetype,
            recommendations=recommendations,
        )
