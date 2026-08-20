"""
Financial DNA API Router.
"""

from fastapi import APIRouter, Path, status

from findna.features.dna.service import DNAService
from findna.schemas.dna import FinancialDNAResult


def create_dna_router(dna_service: DNAService) -> APIRouter:
    """Factory function creating APIRouter for DNA profiles."""
    router = APIRouter(prefix="/api/v1/dna", tags=["Financial DNA Profiles"])

    @router.get(
        "/{session_id}",
        response_model=FinancialDNAResult,
        status_code=status.HTTP_200_OK,
        summary="Get Financial DNA Result",
        description="Retrieves the synthesized 6-axis Radar scores, Archetype persona, and behavioral insights.",
    )
    async def get_dna_profile(
        session_id: str = Path(..., description="Assessment session ID"),
    ) -> FinancialDNAResult:
        return await dna_service.get_dna_profile(session_id)

    return router
