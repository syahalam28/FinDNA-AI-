"""
Product Recommendations API Router.
"""

from fastapi import APIRouter, Path, status

from findna.features.recommendations.service import RecommendationsService
from findna.schemas.recommendations import RecommendationsResponse


def create_recommendations_router(recommendations_service: RecommendationsService) -> APIRouter:
    """Factory function creating APIRouter for product recommendations."""
    router = APIRouter(prefix="/api/v1/recommendations", tags=["Product Matchmaking & Catalog"])

    @router.get(
        "/{session_id}",
        response_model=RecommendationsResponse,
        status_code=status.HTTP_200_OK,
        summary="Get Product Recommendations",
        description="Returns top personalized CIMB Wealth products tailored to user DNA and verified against BNM suitability rules.",
    )
    async def get_recommendations(
        session_id: str = Path(..., description="Assessment session ID"),
    ) -> RecommendationsResponse:
        return await recommendations_service.get_recommendations(session_id)

    return router
