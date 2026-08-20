"""
In-Memory Mock Storage for Coach Feature (Unit Testing).
"""

from findna.features.coach.storage import CoachStorage
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation


class InMemoryCoachStorage(CoachStorage):
    """In-memory test double for coach context."""

    def __init__(
        self,
        dna: FinancialDNAResult | None = None,
        recommendations: list[ProductRecommendation] | None = None,
    ) -> None:
        self.dna = dna
        self.recommendations = recommendations or []
        self.messages: list[dict[str, str]] = []

    async def get_session_context(
        self,
        session_id: str,
    ) -> tuple[FinancialDNAResult | None, list[ProductRecommendation]]:
        return self.dna, self.recommendations

    async def save_chat_message(
        self,
        session_id: str,
        sender: str,
        content: str,
    ) -> None:
        self.messages.append({"session_id": session_id, "sender": sender, "content": content})
