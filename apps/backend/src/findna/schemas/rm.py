"""Relationship Manager (RM) Intelligence Schemas."""

from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field

from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.dna import PsychometricScores
from findna.schemas.recommendations import ProductRecommendation


class PsychometricDriftSummary(BaseModel):
    model_config = ConfigDict(frozen=True)
    drift_detected: bool
    risk_appetite_delta: float
    loss_aversion_delta: float
    previous_archetype: ArchetypeEnum | None = None
    current_archetype: ArchetypeEnum
    drift_severity: str = "NONE"


class ClientSummary(BaseModel):
    model_config = ConfigDict(frozen=True)
    user_id: str
    user_name: str
    session_id: str
    archetype: ArchetypeEnum
    suitability_risk_tier: RiskLevelEnum
    risk_appetite: float
    emotional_resilience: float
    behavioral_drift_flag: bool = Field(
        default=False, description="True if real trades diverge from assessed DNA"
    )
    completed_at: datetime


class RMClientsListResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
    total: int
    limit: int
    offset: int
    clients: list[ClientSummary]


class RMBriefPack(BaseModel):
    model_config = ConfigDict(frozen=True)
    user_id: str
    user_name: str
    session_id: str
    archetype: ArchetypeEnum
    radar_scores: PsychometricScores
    executive_summary: str = Field(
        ..., description="Briefing overview for RM before client consultation"
    )
    recommended_talking_points: list[str] = Field(..., min_length=3)
    psychological_framing_advice: str = Field(
        ..., description="How to frame advice given client's biases"
    )
    recommended_cimb_bundle: list[ProductRecommendation]
    compliance_suitability_notes: str
    psychometric_drift: PsychometricDriftSummary | None = None
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
