"""
Assessment Storage Protocol Interface.
"""

from typing import Any, Protocol

from findna.schemas.assessment import TelemetryEvent
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest
from findna.schemas.recommendations import ProductRecommendation


class AssessmentStorage(Protocol):
    """Abstract interface for persisting and querying assessment sessions."""

    async def create_session(
        self,
        user_id: str,
        user_name: str | None = None,
        session_id: str | None = None,
    ) -> str:
        """Creates new assessment session and returns session_id."""
        ...

    async def get_session(self, session_id: str) -> dict[str, Any] | None:
        """Fetches assessment session by ID."""
        ...

    async def record_telemetry(self, event: TelemetryEvent) -> None:
        """Appends micro-telemetry event."""
        ...

    async def get_telemetry_for_session(self, session_id: str) -> list[TelemetryEvent]:
        """Fetches recorded telemetry events for a session."""
        ...

    async def record_submission(
        self,
        submission: AssessmentSubmissionRequest,
        dna_result: FinancialDNAResult,
        recommendations: list[ProductRecommendation],
    ) -> None:
        """Persists mission submissions, psychometric scores, DNA profile, and recommendations."""
        ...
