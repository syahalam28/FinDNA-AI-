"""
Relationship Manager (RM) Storage Interface Protocol.
"""

from typing import Any, Protocol

from findna.schemas.base import ArchetypeEnum
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation
from findna.schemas.rm import ClientSummary


class RMStorage(Protocol):
    """Abstract interface for RM client portfolio queries and brief pack data retrieval."""

    async def list_clients(
        self,
        search: str | None = None,
        archetype: ArchetypeEnum | None = None,
        drift_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[ClientSummary], int]:
        """Lists assigned RM clients with filtering and pagination."""
        ...

    async def get_client_brief_data(
        self,
        user_id: str,
    ) -> tuple[
        dict[str, Any] | None,  # User info
        FinancialDNAResult | None,  # Current DNA
        list[ProductRecommendation],  # Recommendations
        FinancialDNAResult | None,  # Previous DNA (for drift)
    ]:
        """Retrieves raw data required to assemble RM Brief Pack."""
        ...
