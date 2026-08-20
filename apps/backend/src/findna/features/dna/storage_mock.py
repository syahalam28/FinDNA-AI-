"""
In-Memory Mock Storage for Financial DNA Feature (Unit Testing).
"""

from findna.features.dna.storage import DNAStorage
from findna.schemas.dna import FinancialDNAResult


class InMemoryDNAStorage(DNAStorage):
    """In-memory test double for DNA profiles."""

    def __init__(self, profiles: dict[str, FinancialDNAResult] | None = None) -> None:
        self.profiles: dict[str, FinancialDNAResult] = profiles or {}

    async def get_dna_by_session_id(self, session_id: str) -> FinancialDNAResult | None:
        return self.profiles.get(session_id)

    async def save_dna_profile(self, dna_result: FinancialDNAResult) -> None:
        self.profiles[dna_result.session_id] = dna_result
