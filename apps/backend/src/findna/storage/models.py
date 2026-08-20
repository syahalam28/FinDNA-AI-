"""SQLAlchemy 2.0 ORM Entities matching DB Contracts."""

import uuid
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import JSON

from findna.storage.database import Base


def utcnow() -> datetime:
    return datetime.now(UTC)


class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(32), default="customer", nullable=False, index=True)
    risk_bracket: Mapped[str | None] = mapped_column(String(32), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )

    # Relationships
    sessions: Mapped[list["AssessmentSessionModel"]] = relationship(
        "AssessmentSessionModel", back_populates="user", cascade="all, delete-orphan"
    )
    dna_profiles: Mapped[list["DNAProfileModel"]] = relationship(
        "DNAProfileModel", back_populates="user", cascade="all, delete-orphan"
    )


class AssessmentSessionModel(Base):
    __tablename__ = "assessment_sessions"

    id: Mapped[str] = mapped_column(
        String(64), primary_key=True, default=lambda: f"ses_{uuid.uuid4()}"
    )
    user_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    status: Mapped[str] = mapped_column(
        String(32), default="in_progress", nullable=False, index=True
    )
    current_mission: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )

    # Relationships
    user: Mapped["UserModel"] = relationship("UserModel", back_populates="sessions")
    telemetry_events: Mapped[list["TelemetryEventModel"]] = relationship(
        "TelemetryEventModel", back_populates="session", cascade="all, delete-orphan"
    )
    submissions: Mapped[list["MissionSubmissionModel"]] = relationship(
        "MissionSubmissionModel", back_populates="session", cascade="all, delete-orphan"
    )
    psychometric_score: Mapped["PsychometricScoreModel | None"] = relationship(
        "PsychometricScoreModel",
        back_populates="session",
        uselist=False,
        cascade="all, delete-orphan",
    )
    dna_profile: Mapped["DNAProfileModel | None"] = relationship(
        "DNAProfileModel", back_populates="session", uselist=False, cascade="all, delete-orphan"
    )
    recommendations: Mapped[list["ProductRecommendationModel"]] = relationship(
        "ProductRecommendationModel", back_populates="session", cascade="all, delete-orphan"
    )
    chat_messages: Mapped[list["ChatMessageModel"]] = relationship(
        "ChatMessageModel", back_populates="session", cascade="all, delete-orphan"
    )


class TelemetryEventModel(Base):
    __tablename__ = "telemetry_events"

    id: Mapped[int] = mapped_column(
        BigInteger().with_variant(Integer, "sqlite"), primary_key=True, autoincrement=True
    )
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    mission_id: Mapped[str] = mapped_column(String(32), nullable=False)
    action_type: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    latency_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    payload: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="telemetry_events"
    )


class MissionSubmissionModel(Base):
    __tablename__ = "mission_submissions"
    __table_args__ = (UniqueConstraint("session_id", "mission_id", name="uq_session_mission"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    mission_id: Mapped[str] = mapped_column(String(32), nullable=False)
    raw_choices: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    derived_features: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    submitted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="submissions"
    )


class PsychometricScoreModel(Base):
    __tablename__ = "psychometric_scores"
    __table_args__ = (UniqueConstraint("session_id", name="uq_psychometrics_session"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )
    risk_appetite: Mapped[float] = mapped_column(Float, nullable=False)
    loss_aversion: Mapped[float] = mapped_column(Float, nullable=False)
    time_horizon: Mapped[float] = mapped_column(Float, nullable=False)
    emotional_resilience: Mapped[float] = mapped_column(Float, nullable=False)
    financial_discipline: Mapped[float] = mapped_column(Float, nullable=False)
    market_confidence: Mapped[float] = mapped_column(Float, nullable=False)
    prospect_lambda: Mapped[float | None] = mapped_column(Float, nullable=True)
    hyperbolic_k: Mapped[float | None] = mapped_column(Float, nullable=True)
    panic_psi: Mapped[float | None] = mapped_column(Float, nullable=True)
    budget_fds: Mapped[float | None] = mapped_column(Float, nullable=True)
    cognitive_biases: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    calculated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="psychometric_score"
    )


class DNAProfileModel(Base):
    __tablename__ = "dna_profiles"
    __table_args__ = (UniqueConstraint("session_id", name="uq_dna_session"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )
    user_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    archetype: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    archetype_tagline: Mapped[str] = mapped_column(String(255), default="", nullable=False)
    archetype_badge_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    dna_summary: Mapped[str] = mapped_column(Text, nullable=False)
    key_strengths: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    potential_blindspots: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    radar_vector: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    suitability_risk_tier: Mapped[str] = mapped_column(
        String(32), default="Balanced", nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="dna_profile"
    )
    user: Mapped["UserModel"] = relationship("UserModel", back_populates="dna_profiles")


class CIMBProductModel(Base):
    __tablename__ = "cimb_products"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    product_code: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    risk_level: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    min_investment_myr: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    expected_return_pa: Mapped[float | None] = mapped_column(Float, nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    features: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    target_archetypes: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    suitability_rules: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    cimb_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )

    recommendations: Mapped[list["ProductRecommendationModel"]] = relationship(
        "ProductRecommendationModel", back_populates="product"
    )


class ProductRecommendationModel(Base):
    __tablename__ = "product_recommendations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    product_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("cimb_products.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    match_score: Mapped[float] = mapped_column(Float, nullable=False)
    rank_order: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    match_rationale: Mapped[str] = mapped_column(Text, nullable=False)
    suitability_status: Mapped[str] = mapped_column(String(32), default="suitable", nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="recommendations"
    )
    product: Mapped["CIMBProductModel"] = relationship(
        "CIMBProductModel", back_populates="recommendations"
    )


class RMClientBriefModel(Base):
    __tablename__ = "rm_client_briefs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    rm_id: Mapped[str | None] = mapped_column(
        String(64), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    client_archetype: Mapped[str] = mapped_column(String(64), nullable=False)
    behavioral_drift_flags: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    talking_points: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    recommended_bundle: Mapped[list[dict[str, Any]]] = mapped_column(
        JSON, default=list, nullable=False
    )
    consultation_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class ChatMessageModel(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(
        BigInteger().with_variant(Integer, "sqlite"), primary_key=True, autoincrement=True
    )
    session_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("assessment_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    user_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    sender_role: Mapped[str] = mapped_column(String(16), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )

    session: Mapped["AssessmentSessionModel"] = relationship(
        "AssessmentSessionModel", back_populates="chat_messages"
    )
