"""
In-Memory Mock Storage for Assessment Feature (Unit Testing).
"""

import uuid
from datetime import UTC, datetime
from typing import Any

from findna.features.assessment.storage import AssessmentStorage
from findna.schemas.assessment import TelemetryEvent
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest
from findna.schemas.recommendations import ProductRecommendation


class InMemoryAssessmentStorage(AssessmentStorage):
    """Zero-IO in-memory test double for assessment storage."""

    def __init__(self) -> None:
        self.sessions: dict[str, dict[str, Any]] = {}
        self.telemetry: dict[str, list[TelemetryEvent]] = {}
        self.submissions: dict[str, AssessmentSubmissionRequest] = {}
        self.dna_profiles: dict[str, FinancialDNAResult] = {}
        self.recommendations: dict[str, list[ProductRecommendation]] = {}

    async def create_session(
        self,
        user_id: str,
        user_name: str | None = None,
        session_id: str | None = None,
    ) -> str:
        s_id = session_id or f"ses_{uuid.uuid4()}"
        self.sessions[s_id] = {
            "id": s_id,
            "user_id": user_id,
            "user_name": user_name or "Valued Client",
            "status": "in_progress",
            "current_mission": 1,
            "created_at": datetime.now(UTC),
            "completed_at": None,
        }
        self.telemetry[s_id] = []
        return s_id

    async def get_session(self, session_id: str) -> dict[str, Any] | None:
        return self.sessions.get(session_id)

    async def record_telemetry(self, event: TelemetryEvent) -> None:
        if event.session_id not in self.telemetry:
            self.telemetry[event.session_id] = []
        self.telemetry[event.session_id].append(event)

    async def get_telemetry_for_session(self, session_id: str) -> list[TelemetryEvent]:
        return list(self.telemetry.get(session_id, []))

    async def record_submission(
        self,
        submission: AssessmentSubmissionRequest,
        dna_result: FinancialDNAResult,
        recommendations: list[ProductRecommendation],
    ) -> None:
        s_id = submission.session_id
        if s_id in self.sessions:
            self.sessions[s_id]["status"] = "completed"
            self.sessions[s_id]["completed_at"] = datetime.now(UTC)
        self.submissions[s_id] = submission
        self.dna_profiles[s_id] = dna_result
        self.recommendations[s_id] = recommendations
