"""
Relationship Manager (RM) Portal API Router.
"""

from fastapi import APIRouter, Path, Query, status

from findna.features.rm.service import RMService
from findna.schemas.base import ArchetypeEnum
from findna.schemas.rm import RMBriefPack, RMClientsListResponse


def create_rm_router(rm_service: RMService) -> APIRouter:
    """Factory function creating APIRouter for Relationship Manager portal."""
    router = APIRouter(prefix="/api/v1/rm", tags=["Relationship Manager (RM) Portal"])

    @router.get(
        "/clients",
        response_model=RMClientsListResponse,
        status_code=status.HTTP_200_OK,
        summary="List RM Clients & Rosters",
        description="Retrieves assigned clients with search, archetype filtering, drift flags, and pagination.",
    )
    async def list_clients(
        search: str | None = Query(None, description="Search by client name or ID"),
        archetype: ArchetypeEnum | None = Query(
            None, description="Filter by Financial DNA Archetype"
        ),
        drift_only: bool = Query(
            False, description="Filter only clients with active behavioral drift alerts"
        ),
        limit: int = Query(50, ge=1, le=100, description="Page limit"),
        offset: int = Query(0, ge=0, description="Page offset"),
    ) -> RMClientsListResponse:
        return await rm_service.list_clients(
            search=search,
            archetype=archetype,
            drift_only=drift_only,
            limit=limit,
            offset=offset,
        )

    @router.get(
        "/client/{user_id}/brief",
        response_model=RMBriefPack,
        status_code=status.HTTP_200_OK,
        summary="Generate 1-Page RM Client Brief Pack",
        description="Generates AI-powered client briefing pack with talking points, psychological framing, drift analysis, and BNM compliance notes.",
    )
    async def get_client_brief_pack(
        user_id: str = Path(..., description="Client user ID"),
    ) -> RMBriefPack:
        return await rm_service.get_client_brief_pack(user_id)

    return router
