"""
Assessment Service Layer orchestrating dependency fetch -> pure logic / AI pipeline -> persist.
"""

import time
from datetime import UTC, datetime

from findna.features.agents.pipeline import FinancialDNAPipeline
from findna.features.assessment.logic import (
    build_default_missions,
    validate_session_active,
    validate_submission_payload,
)
from findna.features.assessment.storage import AssessmentStorage
from findna.platform.logging import correlation_id_ctx, get_logger
from findna.schemas.assessment import (
    AssessmentStartRequest,
    AssessmentStartResponse,
    TelemetryEvent,
    TelemetryIngestResponse,
)
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest

logger = get_logger(__name__)


class AssessmentService:
    """Service handling assessment lifecycle and orchestrating Multi-Agent AI evaluation."""

    def __init__(
        self,
        storage: AssessmentStorage,
        pipeline: FinancialDNAPipeline,
    ) -> None:
        self.storage = storage
        self.pipeline = pipeline

    async def start_assessment(self, request: AssessmentStartRequest) -> AssessmentStartResponse:
        """Starts a new assessment session."""
        start_time = time.perf_counter()
        logger.info(
            f"Starting assessment session for user {request.user_id}",
            extra={"operation": "assessment_start", "user_id": request.user_id},
        )

        session_id = await self.storage.create_session(
            user_id=request.user_id,
            user_name=request.user_name,
        )

        missions = build_default_missions()
        response = AssessmentStartResponse(
            session_id=session_id,
            user_id=request.user_id,
            created_at=datetime.now(UTC),
            missions=missions,
        )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Assessment session started: {session_id}",
            extra={
                "operation": "assessment_start_complete",
                "session_id": session_id,
                "duration_ms": duration_ms,
            },
        )
        return response

    async def ingest_telemetry(self, event: TelemetryEvent) -> TelemetryIngestResponse:
        """Records a micro-telemetry event."""
        start_time = time.perf_counter()
        logger.debug(
            f"Ingesting telemetry event '{event.event_type}' for session {event.session_id}",
            extra={
                "operation": "telemetry_ingest",
                "session_id": event.session_id,
                "event_type": event.event_type,
            },
        )

        session = await self.storage.get_session(event.session_id)
        validate_session_active(session, event.session_id)

        await self.storage.record_telemetry(event)

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.debug(
            f"Ingested telemetry event '{event.event_type}' for session {event.session_id}",
            extra={"operation": "telemetry_ingest_complete", "duration_ms": duration_ms},
        )
        correlation_id = correlation_id_ctx.get()
        return TelemetryIngestResponse(
            status="acknowledged",
            events_recorded=1,
            correlation_id=correlation_id,
        )

    async def submit_assessment(
        self, submission: AssessmentSubmissionRequest
    ) -> FinancialDNAResult:
        """Submits all completed missions and executes the 5-Agent Multi-Agent Pipeline."""
        start_time = time.perf_counter()
        session_id = submission.session_id
        logger.info(
            f"Submitting assessment for session {session_id}",
            extra={
                "operation": "assessment_submit_start",
                "session_id": session_id,
                "user_id": submission.user_id,
            },
        )

        # 1. Fetch dependencies & validate session status
        session = await self.storage.get_session(session_id)
        validate_session_active(session, session_id)
        validate_submission_payload(submission)

        # 2. Fetch recorded telemetry
        telemetry = await self.storage.get_telemetry_for_session(session_id)

        # 3. Execute 5-Agent AI Pipeline
        pipeline_context = await self.pipeline.execute_pipeline(
            submission=submission,
            raw_telemetry=telemetry,
        )

        if not pipeline_context.dna_result:
            msg = "Pipeline failed to produce Financial DNA result."
            raise RuntimeError(msg)

        # 4. Persist result
        await self.storage.record_submission(
            submission=submission,
            dna_result=pipeline_context.dna_result,
            recommendations=pipeline_context.recommendations,
        )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Assessment completed and DNA generated for session {session_id} ({pipeline_context.dna_result.archetype.value})",
            extra={
                "operation": "assessment_submit_complete",
                "session_id": session_id,
                "duration_ms": duration_ms,
                "archetype": pipeline_context.dna_result.archetype.value,
            },
        )
        return pipeline_context.dna_result
