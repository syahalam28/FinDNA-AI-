"""Health Check API Router."""

from fastapi import APIRouter, status

from findna.features.health.schemas import SystemHealthResponse
from findna.features.health.service import HealthService


def create_health_router(health_service: HealthService) -> APIRouter:
    """Factory function creating APIRouter with injected HealthService."""
    router = APIRouter(prefix="/api/v1", tags=["Health & Diagnostics"])

    @router.get(
        "/health",
        response_model=SystemHealthResponse,
        status_code=status.HTTP_200_OK,
        summary="System Health & Diagnostics",
        description="Returns real-time health status of API service and database connectivity.",
    )
    async def get_health() -> SystemHealthResponse:
        return await health_service.get_system_health()

    return router
