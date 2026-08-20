"""
Product Recommendations Service Layer.
"""

import time

from findna.features.recommendations.storage import RecommendationsStorage
from findna.platform.exceptions import NotFoundException
from findna.platform.logging import get_logger
from findna.schemas.recommendations import RecommendationsResponse

logger = get_logger(__name__)


class RecommendationsService:
    """Service handling retrieval of personalized CIMB Wealth product recommendations."""

    def __init__(self, storage: RecommendationsStorage) -> None:
        self.storage = storage

    async def get_recommendations(self, session_id: str) -> RecommendationsResponse:
        """Retrieves tailored recommendations for a completed session."""
        start_time = time.perf_counter()
        logger.info(
            f"Retrieving product recommendations for session {session_id}",
            extra={"operation": "recommendations_get_start", "session_id": session_id},
        )

        response = await self.storage.get_recommendations_for_session(session_id)
        if not response:
            raise NotFoundException(
                detail=f"Recommendations for session '{session_id}' not found.",
                error_code="RECOMMENDATIONS_NOT_FOUND",
            )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Retrieved {len(response.recommendations)} recommendations for session {session_id}",
            extra={
                "operation": "recommendations_get_complete",
                "session_id": session_id,
                "duration_ms": duration_ms,
            },
        )
        return response
