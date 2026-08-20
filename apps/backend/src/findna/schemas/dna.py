"""Financial DNA & Psychometric Results Schemas."""

from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field

from findna.schemas.base import ArchetypeEnum, CognitiveBiasEnum, RiskLevelEnum


class PsychometricScores(BaseModel):
    model_config = ConfigDict(frozen=True)
    risk_appetite: float = Field(
        ..., ge=0.0, le=100.0, description="Willingness to take capital risk"
    )
    loss_aversion: float = Field(
        ..., ge=0.0, le=100.0, description="Pain sensitivity to financial losses"
    )
    time_horizon: float = Field(
        ..., ge=0.0, le=100.0, description="Patience and compound horizon orientation"
    )
    emotional_resilience: float = Field(
        ..., ge=0.0, le=100.0, description="Composure under market volatility"
    )
    financial_discipline: float = Field(
        ..., ge=0.0, le=100.0, description="Budgeting structure and impulse control"
    )
    market_confidence: float = Field(
        ..., ge=0.0, le=100.0, description="Conviction during dip opportunities"
    )
    cognitive_biases: list[CognitiveBiasEnum] = Field(default_factory=list)


class FinancialDNAResult(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str
    user_id: str
    archetype: ArchetypeEnum
    archetype_tagline: str = Field(..., description="Short headline describing financial persona")
    archetype_badge_url: str | None = None
    radar_scores: PsychometricScores
    dna_summary: str = Field(..., description="AI narrative analyzing behavioral tendencies")
    key_strengths: list[str] = Field(..., min_length=2)
    potential_blindspots: list[str] = Field(..., min_length=2)
    suitability_risk_tier: RiskLevelEnum
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
