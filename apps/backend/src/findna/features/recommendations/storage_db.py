"""
SQLAlchemy Async Database Adapter for Recommendations Storage.
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker

from findna.features.recommendations.catalog import CIMB_PRODUCT_CATALOG
from findna.features.recommendations.storage import RecommendationsStorage
from findna.platform.logging import get_logger
from findna.schemas.base import ArchetypeEnum
from findna.schemas.recommendations import ProductRecommendation, RecommendationsResponse
from findna.storage.models import (
    DNAProfileModel,
    ProductRecommendationModel,
)

logger = get_logger(__name__)


class SqlRecommendationsStorage(RecommendationsStorage):
    """Production database adapter implementing RecommendationsStorage."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async def get_recommendations_for_session(
        self, session_id: str
    ) -> RecommendationsResponse | None:
        async with self.session_factory() as session:
            # Fetch DNA profile to get archetype & user_id
            dna_stmt = select(DNAProfileModel).where(DNAProfileModel.session_id == session_id)
            dna_res = await session.execute(dna_stmt)
            dna_obj = dna_res.scalar_one_or_none()
            if not dna_obj:
                return None

            # Fetch recommendations
            rec_stmt = (
                select(ProductRecommendationModel)
                .where(ProductRecommendationModel.session_id == session_id)
                .order_by(ProductRecommendationModel.rank_order.asc())
            )
            rec_res = await session.execute(rec_stmt)
            rec_records = rec_res.scalars().all()

            # Map catalog metadata
            catalog_map = {p.id: p for p in CIMB_PRODUCT_CATALOG}
            recs: list[ProductRecommendation] = []

            for r in rec_records:
                cat_prod = catalog_map.get(r.product_id)
                if cat_prod:
                    recs.append(
                        ProductRecommendation(
                            product_id=cat_prod.id,
                            product_name=cat_prod.name,
                            category=cat_prod.category,
                            match_score=r.match_score,
                            risk_level=cat_prod.risk_level,
                            expected_return_pct=cat_prod.expected_return_pa,
                            min_investment_myr=cat_prod.min_investment_myr,
                            recommendation_reason=r.match_rationale,
                            cimb_product_url=cat_prod.cimb_url,
                            regulatory_suitability_passed=(r.suitability_status == "suitable"),
                        )
                    )

            return RecommendationsResponse(
                session_id=session_id,
                user_id=dna_obj.user_id,
                archetype=ArchetypeEnum(dna_obj.archetype),
                recommendations=recs,
            )

    async def save_recommendations(
        self,
        session_id: str,
        user_id: str,
        archetype: ArchetypeEnum,
        recommendations: list[ProductRecommendation],
    ) -> None:
        async with self.session_factory() as session, session.begin():
            for rank, rec in enumerate(recommendations, start=1):
                rec_model = ProductRecommendationModel(
                    session_id=session_id,
                    product_id=rec.product_id,
                    match_score=rec.match_score,
                    rank_order=rank,
                    match_rationale=rec.recommendation_reason,
                    suitability_status="suitable"
                    if rec.regulatory_suitability_passed
                    else "restricted",
                )
                session.add(rec_model)
