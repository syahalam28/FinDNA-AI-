"""
In-Memory Mock Storage for Relationship Manager (RM) Feature (Unit Testing).
"""

from typing import Any

from findna.features.rm.storage import RMStorage
from findna.schemas.base import ArchetypeEnum
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation
from findna.schemas.rm import ClientSummary


class InMemoryRMStorage(RMStorage):
    """In-memory test double for RM storage."""

    def __init__(
        self,
        clients: list[ClientSummary] | None = None,
        client_data_map: dict[
            str,
            tuple[
                dict[str, Any],
                FinancialDNAResult,
                list[ProductRecommendation],
                FinancialDNAResult | None,
            ],
        ]
        | None = None,
    ) -> None:
        self.clients: list[ClientSummary] = clients or []
        self.client_data_map = client_data_map or {}

    async def list_clients(
        self,
        search: str | None = None,
        archetype: ArchetypeEnum | None = None,
        drift_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[ClientSummary], int]:
        filtered = self.clients

        if search:
            s_lower = search.lower()
            filtered = [
                c
                for c in filtered
                if s_lower in c.user_name.lower() or s_lower in c.user_id.lower()
            ]

        if archetype:
            filtered = [c for c in filtered if c.archetype == archetype]

        if drift_only:
            filtered = [c for c in filtered if c.behavioral_drift_flag is True]

        total = len(filtered)
        return filtered[offset : offset + limit], total

    async def get_client_brief_data(
        self,
        user_id: str,
    ) -> tuple[
        dict[str, Any] | None,
        FinancialDNAResult | None,
        list[ProductRecommendation],
        FinancialDNAResult | None,
    ]:
        data = self.client_data_map.get(user_id)
        if not data:
            return None, None, [], None
        return data[0], data[1], data[2], data[3]
