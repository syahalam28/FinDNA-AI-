"""
Assessment API Router.
"""

from fastapi import APIRouter, status

from findna.features.assessment.service import AssessmentService
from findna.schemas.assessment import (
    AssessmentStartRequest,
    AssessmentStartResponse,
    TelemetryEvent,
    TelemetryIngestResponse,
)
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest


def create_assessment_router(assessment_service: AssessmentService) -> APIRouter:
    """Factory function creating APIRouter for Assessment with injected AssessmentService."""
    router = APIRouter(prefix="/api/v1/assessment", tags=["Assessment & Gameplay"])

    @router.post(
        "/start",
        response_model=AssessmentStartResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Start Assessment Session",
        description="Initializes a new gamified 4-mission assessment session for a customer.",
    )
    async def start_assessment(request: AssessmentStartRequest) -> AssessmentStartResponse:
        return await assessment_service.start_assessment(request)

    @router.post(
        "/telemetry",
        response_model=TelemetryIngestResponse,
        status_code=status.HTTP_202_ACCEPTED,
        summary="Ingest Micro-Telemetry Event",
        description="Streams real-time behavioral telemetry (hover switches, latency, jitter clicks).",
    )
    async def ingest_telemetry(event: TelemetryEvent) -> TelemetryIngestResponse:
        return await assessment_service.ingest_telemetry(event)

    @router.post(
        "/submit",
        response_model=FinancialDNAResult,
        status_code=status.HTTP_200_OK,
        summary="Submit Assessment & Synthesize DNA",
        description="Submits all 4 mission payloads, runs the 5-Agent Multi-Agent AI Pipeline, and returns Financial DNA.",
    )
    async def submit_assessment(submission: AssessmentSubmissionRequest) -> FinancialDNAResult:
        return await assessment_service.submit_assessment(submission)

    return router
