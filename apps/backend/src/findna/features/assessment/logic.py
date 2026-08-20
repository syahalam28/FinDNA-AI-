"""
Pure Business Logic for Assessment Session Management.
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from typing import Any

from findna.platform.exceptions import ConflictException, NotFoundException, ValidationException
from findna.schemas.assessment import MissionMetadata
from findna.schemas.base import MissionStatusEnum
from findna.schemas.missions import AssessmentSubmissionRequest


def build_default_missions() -> list[MissionMetadata]:
    """Builds the 4 gamified behavioral assessment missions."""
    return [
        MissionMetadata(
            mission_id="mission_1",
            title="Treasure Choice",
            subtitle="Explore baseline vs loss gambles and asymmetric bets under Prospect Theory.",
            status=MissionStatusEnum.NOT_STARTED,
            estimated_duration_sec=45,
        ),
        MissionMetadata(
            mission_id="mission_2",
            title="Market Crash Simulation",
            subtitle="Navigate a simulated high-volatility flash crash and test your panic resilience.",
            status=MissionStatusEnum.NOT_STARTED,
            estimated_duration_sec=60,
        ),
        MissionMetadata(
            mission_id="mission_3",
            title="Delayed Reward Challenge",
            subtitle="Calibrate your compound patience and hyperbolic discounting preferences.",
            status=MissionStatusEnum.NOT_STARTED,
            estimated_duration_sec=45,
        ),
        MissionMetadata(
            mission_id="mission_4",
            title="Lifestyle & Shock Simulator",
            subtitle="Allocate budget under 50/30/20 rules and manage unexpected financial emergencies.",
            status=MissionStatusEnum.NOT_STARTED,
            estimated_duration_sec=60,
        ),
    ]


def validate_session_active(session: dict[str, Any] | None, session_id: str) -> None:
    """Ensures assessment session exists and is currently in progress."""
    if session is None:
        raise NotFoundException(
            detail=f"Assessment session '{session_id}' not found.",
            error_code="SESSION_NOT_FOUND",
        )
    if session.get("status") == "completed":
        raise ConflictException(
            detail=f"Assessment session '{session_id}' has already been completed.",
            error_code="SESSION_ALREADY_COMPLETED",
        )


def validate_submission_payload(submission: AssessmentSubmissionRequest) -> None:
    """Validates completeness of mission payloads before pipeline execution."""
    if not submission.mission_2.actions:
        raise ValidationException(
            detail="Mission 2 requires at least one market action.",
            error_code="INVALID_MISSION_2_ACTIONS",
        )
    if len(submission.mission_3.choices) < 4:
        raise ValidationException(
            detail="Mission 3 requires choices for all 4 time horizons.",
            error_code="INVALID_MISSION_3_CHOICES",
        )
