"""
Coach Storage Interface Protocol.
"""

from typing import Protocol

from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation


class CoachStorage(Protocol):
    """Abstract interface for querying coach context and recording chat messages."""

    async def get_session_context(
        self,
        session_id: str,
    ) -> tuple[FinancialDNAResult | None, list[ProductRecommendation]]:
        """Retrieves DNA profile and recommendations for context-aware coaching."""
        ...

    async def save_chat_message(
        self,
        session_id: str,
        sender: str,
        content: str,
    ) -> None:
        """Persists chat message history."""
        ...
