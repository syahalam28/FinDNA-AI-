"""Assessment Session & Telemetry Schemas."""

from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from findna.schemas.base import MissionStatusEnum


class MissionMetadata(BaseModel):
    model_config = ConfigDict(frozen=True)
    mission_id: str = Field(..., description="e.g. mission_1, mission_2, mission_3, mission_4")
    title: str = Field(..., description="Display title for mission")
    subtitle: str = Field(..., description="Short narrative preview")
    status: MissionStatusEnum = Field(default=MissionStatusEnum.NOT_STARTED)
    estimated_duration_sec: int = Field(default=45)


class AssessmentStartRequest(BaseModel):
    model_config = ConfigDict(frozen=True)
    user_id: str = Field(
        ..., min_length=3, max_length=64, description="Unique customer/user identifier"
    )
    user_name: str | None = Field(default=None, max_length=120, description="Customer display name")
    referral_source: str | None = Field(default="cimb_clicks_web", max_length=64)


class AssessmentStartResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str = Field(..., description="Unique assessment session UUIDv4")
    user_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    missions: list[MissionMetadata]


class TelemetryEvent(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str = Field(..., description="Assessment session ID")
    mission_id: str = Field(..., description="mission_1 | mission_2 | mission_3 | mission_4")
    event_type: str = Field(
        ..., description="hover_switch | choice_selected | panic_trigger | slider_adjust"
    )
    latency_ms: int = Field(..., ge=0, description="Milliseconds elapsed since challenge render")
    payload: dict[str, Any] = Field(
        default_factory=dict, description="Mission-specific micro-telemetry metrics"
    )
    client_timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TelemetryIngestResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
    status: str = Field(default="acknowledged")
    events_recorded: int = Field(default=1)
    correlation_id: str
