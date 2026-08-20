"""
SQLAlchemy Async Database Adapter for Financial DNA Storage.
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker

from findna.features.dna.storage import DNAStorage
from findna.platform.logging import get_logger
from findna.schemas.base import ArchetypeEnum, CognitiveBiasEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult, PsychometricScores
from findna.storage.models import DNAProfileModel, PsychometricScoreModel

logger = get_logger(__name__)


class SqlDNAStorage(DNAStorage):
    """Production database adapter implementing DNAStorage via SQLAlchemy 2.0."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async def get_dna_by_session_id(self, session_id: str) -> FinancialDNAResult | None:
        async with self.session_factory() as session:
            # Fetch DNA profile
            dna_stmt = select(DNAProfileModel).where(DNAProfileModel.session_id == session_id)
            dna_res = await session.execute(dna_stmt)
            dna_obj = dna_res.scalar_one_or_none()
            if not dna_obj:
                return None

            # Fetch associated psychometrics
            score_stmt = select(PsychometricScoreModel).where(
                PsychometricScoreModel.session_id == session_id
            )
            score_res = await session.execute(score_stmt)
            score_obj = score_res.scalar_one_or_none()

            biases = (
                [
                    CognitiveBiasEnum(b)
                    for b in score_obj.cognitive_biases
                    if b in CognitiveBiasEnum._value2member_map_
                ]
                if score_obj and score_obj.cognitive_biases
                else []
            )

            radar = PsychometricScores(
                risk_appetite=score_obj.risk_appetite if score_obj else 50.0,
                loss_aversion=score_obj.loss_aversion if score_obj else 50.0,
                time_horizon=score_obj.time_horizon if score_obj else 50.0,
                emotional_resilience=score_obj.emotional_resilience if score_obj else 50.0,
                financial_discipline=score_obj.financial_discipline if score_obj else 50.0,
                market_confidence=score_obj.market_confidence if score_obj else 50.0,
                cognitive_biases=biases,
            )

            return FinancialDNAResult(
                session_id=dna_obj.session_id,
                user_id=dna_obj.user_id,
                archetype=ArchetypeEnum(dna_obj.archetype),
                archetype_tagline=dna_obj.archetype_tagline,
                archetype_badge_url=dna_obj.archetype_badge_url,
                radar_scores=radar,
                dna_summary=dna_obj.dna_summary,
                key_strengths=list(dna_obj.key_strengths),
                potential_blindspots=list(dna_obj.potential_blindspots),
                suitability_risk_tier=RiskLevelEnum(dna_obj.suitability_risk_tier),
                created_at=dna_obj.created_at,
            )

    async def save_dna_profile(self, dna_result: FinancialDNAResult) -> None:
        async with self.session_factory() as session, session.begin():
            existing = await session.scalar(
                select(DNAProfileModel).where(DNAProfileModel.session_id == dna_result.session_id)
            )
            if existing:
                existing.archetype = dna_result.archetype.value
                existing.archetype_tagline = dna_result.archetype_tagline
                existing.archetype_badge_url = dna_result.archetype_badge_url
                existing.dna_summary = dna_result.dna_summary
                existing.key_strengths = dna_result.key_strengths
                existing.potential_blindspots = dna_result.potential_blindspots
                existing.suitability_risk_tier = dna_result.suitability_risk_tier.value
            else:
                dna_model = DNAProfileModel(
                    session_id=dna_result.session_id,
                    user_id=dna_result.user_id,
                    archetype=dna_result.archetype.value,
                    archetype_tagline=dna_result.archetype_tagline,
                    archetype_badge_url=dna_result.archetype_badge_url,
                    dna_summary=dna_result.dna_summary,
                    key_strengths=dna_result.key_strengths,
                    potential_blindspots=dna_result.potential_blindspots,
                    radar_vector=dna_result.radar_scores.model_dump(),
                    suitability_risk_tier=dna_result.suitability_risk_tier.value,
                )
                session.add(dna_model)
