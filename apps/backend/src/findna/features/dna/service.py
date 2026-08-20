"""
Financial DNA Service Layer.
"""

import time

from findna.features.dna.storage import DNAStorage
from findna.platform.exceptions import NotFoundException
from findna.platform.logging import get_logger
from findna.schemas.dna import FinancialDNAResult

logger = get_logger(__name__)


class DNAService:
    """Service providing query and retrieval capabilities for Financial DNA profiles."""

    def __init__(self, storage: DNAStorage) -> None:
        self.storage = storage

    async def get_dna_profile(self, session_id: str) -> FinancialDNAResult:
        """Retrieves synthesized Financial DNA result for a given session ID."""
        start_time = time.perf_counter()
        logger.info(
            f"Retrieving Financial DNA profile for session {session_id}",
            extra={"operation": "dna_get_start", "session_id": session_id},
        )

        dna = await self.storage.get_dna_by_session_id(session_id)
        if not dna:
            raise NotFoundException(
                detail=f"Financial DNA profile for session '{session_id}' not found.",
                error_code="DNA_PROFILE_NOT_FOUND",
            )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Retrieved Financial DNA for session {session_id}: Archetype={dna.archetype.value}",
            extra={
                "operation": "dna_get_complete",
                "session_id": session_id,
                "duration_ms": duration_ms,
            },
        )
        return dna
