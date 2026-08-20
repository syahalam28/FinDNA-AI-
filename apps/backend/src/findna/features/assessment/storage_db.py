"""
SQLAlchemy Async Database Adapter for Assessment Storage.
"""

import uuid
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker

from findna.features.assessment.storage import AssessmentStorage
from findna.platform.logging import get_logger
from findna.schemas.assessment import TelemetryEvent
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest
from findna.schemas.recommendations import ProductRecommendation
from findna.storage.models import (
    AssessmentSessionModel,
    DNAProfileModel,
    MissionSubmissionModel,
    ProductRecommendationModel,
    PsychometricScoreModel,
    TelemetryEventModel,
    UserModel,
)

logger = get_logger(__name__)


class SqlAssessmentStorage(AssessmentStorage):
    """Production database adapter implementing AssessmentStorage via SQLAlchemy 2.0."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async def create_session(
        self,
        user_id: str,
        user_name: str | None = None,
        session_id: str | None = None,
    ) -> str:
        s_id = session_id or f"ses_{uuid.uuid4()}"
        async with self.session_factory() as session, session.begin():
            # 1. Ensure user exists
            user_stmt = select(UserModel).where(UserModel.id == user_id)
            res = await session.execute(user_stmt)
            user = res.scalar_one_or_none()
            if not user:
                user = UserModel(
                    id=user_id,
                    email=f"{user_id}@findna.cimb.com.my",
                    full_name=user_name or "Valued Client",
                    role="customer",
                )
                session.add(user)

            # 2. Create assessment session
            assessment_session = AssessmentSessionModel(
                id=s_id,
                user_id=user_id,
                status="in_progress",
                current_mission=1,
                started_at=datetime.now(UTC),
            )
            session.add(assessment_session)

        return s_id

    async def get_session(self, session_id: str) -> dict[str, Any] | None:
        async with self.session_factory() as session:
            stmt = select(AssessmentSessionModel).where(AssessmentSessionModel.id == session_id)
            res = await session.execute(stmt)
            obj = res.scalar_one_or_none()
            if not obj:
                return None
            return {
                "id": obj.id,
                "user_id": obj.user_id,
                "status": obj.status,
                "current_mission": obj.current_mission,
                "started_at": obj.started_at,
                "completed_at": obj.completed_at,
            }

    async def record_telemetry(self, event: TelemetryEvent) -> None:
        async with self.session_factory() as session, session.begin():
            telemetry_model = TelemetryEventModel(
                session_id=event.session_id,
                mission_id=event.mission_id,
                action_type=event.event_type,
                latency_ms=event.latency_ms,
                payload=event.payload,
                created_at=event.client_timestamp,
            )
            session.add(telemetry_model)

    async def get_telemetry_for_session(self, session_id: str) -> list[TelemetryEvent]:
        async with self.session_factory() as session:
            stmt = (
                select(TelemetryEventModel)
                .where(TelemetryEventModel.session_id == session_id)
                .order_by(TelemetryEventModel.id.asc())
            )
            res = await session.execute(stmt)
            records = res.scalars().all()
            return [
                TelemetryEvent(
                    session_id=r.session_id,
                    mission_id=r.mission_id,
                    event_type=r.action_type,
                    latency_ms=r.latency_ms,
                    payload=r.payload,
                    client_timestamp=r.created_at,
                )
                for r in records
            ]

    async def record_submission(
        self,
        submission: AssessmentSubmissionRequest,
        dna_result: FinancialDNAResult,
        recommendations: list[ProductRecommendation],
    ) -> None:
        async with self.session_factory() as session, session.begin():
            # 1. Update session status
            upd = (
                update(AssessmentSessionModel)
                .where(AssessmentSessionModel.id == submission.session_id)
                .values(status="completed", completed_at=datetime.now(UTC), current_mission=4)
            )
            await session.execute(upd)

            # 2. Record mission submissions
            missions_data = [
                ("mission_1", submission.mission_1.model_dump()),
                ("mission_2", submission.mission_2.model_dump()),
                ("mission_3", submission.mission_3.model_dump()),
                ("mission_4", submission.mission_4.model_dump()),
            ]
            for m_id, raw in missions_data:
                sub_model = MissionSubmissionModel(
                    session_id=submission.session_id,
                    mission_id=m_id,
                    raw_choices=raw,
                    derived_features={},
                )
                session.add(sub_model)

            # 3. Record psychometric scores
            radar = dna_result.radar_scores
            score_model = PsychometricScoreModel(
                session_id=submission.session_id,
                risk_appetite=radar.risk_appetite,
                loss_aversion=radar.loss_aversion,
                time_horizon=radar.time_horizon,
                emotional_resilience=radar.emotional_resilience,
                financial_discipline=radar.financial_discipline,
                market_confidence=radar.market_confidence,
                cognitive_biases=[b.value for b in radar.cognitive_biases],
            )
            session.add(score_model)

            # 4. Record DNA profile
            dna_model = DNAProfileModel(
                session_id=submission.session_id,
                user_id=submission.user_id,
                archetype=dna_result.archetype.value,
                archetype_tagline=dna_result.archetype_tagline,
                archetype_badge_url=dna_result.archetype_badge_url,
                dna_summary=dna_result.dna_summary,
                key_strengths=dna_result.key_strengths,
                potential_blindspots=dna_result.potential_blindspots,
                radar_vector=radar.model_dump(),
                suitability_risk_tier=dna_result.suitability_risk_tier.value,
            )
            session.add(dna_model)

            # 5. Record Product Recommendations
            for rank, rec in enumerate(recommendations, start=1):
                rec_model = ProductRecommendationModel(
                    session_id=submission.session_id,
                    product_id=rec.product_id,
                    match_score=rec.match_score,
                    rank_order=rank,
                    match_rationale=rec.recommendation_reason,
                    suitability_status="suitable"
                    if rec.regulatory_suitability_passed
                    else "restricted",
                )
                session.add(rec_model)
