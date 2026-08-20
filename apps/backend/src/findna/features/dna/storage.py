"""
DNA Storage Interface Protocol.
"""

from typing import Protocol

from findna.schemas.dna import FinancialDNAResult


class DNAStorage(Protocol):
    """Abstract interface for querying Financial DNA profiles."""

    async def get_dna_by_session_id(self, session_id: str) -> FinancialDNAResult | None:
        """Retrieves Financial DNA profile for a given session ID."""
        ...

    async def save_dna_profile(self, dna_result: FinancialDNAResult) -> None:
        """Saves or updates Financial DNA profile."""
        ...
