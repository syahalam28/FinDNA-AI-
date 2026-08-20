"""
SQLAlchemy Async Database Adapter for Relationship Manager (RM) Storage.
"""

from typing import Any

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker

from findna.features.dna.storage_db import SqlDNAStorage
from findna.features.recommendations.storage_db import SqlRecommendationsStorage
from findna.features.rm.storage import RMStorage
from findna.platform.logging import get_logger
from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation
from findna.schemas.rm import ClientSummary
from findna.storage.models import DNAProfileModel, UserModel

logger = get_logger(__name__)


class SqlRMStorage(RMStorage):
    """Production database adapter implementing RMStorage."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session_factory = async_sessionmaker(engine, expire_on_commit=False)
        self.dna_storage = SqlDNAStorage(engine)
        self.recommendations_storage = SqlRecommendationsStorage(engine)

    async def list_clients(
        self,
        search: str | None = None,
        archetype: ArchetypeEnum | None = None,
        drift_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[ClientSummary], int]:
        async with self.session_factory() as session:
            # Query users who have DNA profiles
            stmt = (
                select(UserModel, DNAProfileModel)
                .join(DNAProfileModel, UserModel.id == DNAProfileModel.user_id)
                .order_by(DNAProfileModel.created_at.desc())
            )

            if search:
                pattern = f"%{search}%"
                stmt = stmt.where(
                    UserModel.full_name.ilike(pattern)
                    | UserModel.email.ilike(pattern)
                    | UserModel.id.ilike(pattern)
                )

            if archetype:
                stmt = stmt.where(DNAProfileModel.archetype == archetype.value)

            # Count total
            count_stmt = select(func.count()).select_from(stmt.subquery())
            total_count = (await session.scalar(count_stmt)) or 0

            # Paginate
            paginated_stmt = stmt.offset(offset).limit(limit)
            result = await session.execute(paginated_stmt)
            rows = result.all()

            clients: list[ClientSummary] = []
            for user, dna in rows:
                radar_dict = dna.radar_vector or {}
                clients.append(
                    ClientSummary(
                        user_id=user.id,
                        user_name=user.full_name,
                        session_id=dna.session_id,
                        archetype=ArchetypeEnum(dna.archetype),
                        suitability_risk_tier=RiskLevelEnum(dna.suitability_risk_tier),
                        risk_appetite=float(radar_dict.get("risk_appetite", 50.0)),
                        emotional_resilience=float(radar_dict.get("emotional_resilience", 50.0)),
                        behavioral_drift_flag=False,
                        completed_at=dna.created_at,
                    )
                )

            return clients, total_count

    async def get_client_brief_data(
        self,
        user_id: str,
    ) -> tuple[
        dict[str, Any] | None,
        FinancialDNAResult | None,
        list[ProductRecommendation],
        FinancialDNAResult | None,
    ]:
        async with self.session_factory() as session:
            # 1. Fetch User
            user_stmt = select(UserModel).where(UserModel.id == user_id)
            user_res = await session.execute(user_stmt)
            user = user_res.scalar_one_or_none()
            if not user:
                return None, None, [], None

            user_dict = {
                "id": user.id,
                "full_name": user.full_name,
                "email": user.email,
                "role": user.role,
            }

            # 2. Fetch all DNA profiles ordered by date descending
            dna_stmt = (
                select(DNAProfileModel)
                .where(DNAProfileModel.user_id == user_id)
                .order_by(DNAProfileModel.created_at.desc())
                .limit(2)
            )
            dna_res = await session.execute(dna_stmt)
            dna_records = dna_res.scalars().all()

            if not dna_records:
                return user_dict, None, [], None

            latest_session_id = dna_records[0].session_id
            current_dna = await self.dna_storage.get_dna_by_session_id(latest_session_id)

            prev_dna: FinancialDNAResult | None = None
            if len(dna_records) > 1:
                prev_dna = await self.dna_storage.get_dna_by_session_id(dna_records[1].session_id)

            # 3. Fetch recommendations for current session
            recs_resp = await self.recommendations_storage.get_recommendations_for_session(
                latest_session_id
            )
            recs = recs_resp.recommendations if recs_resp else []

            return user_dict, current_dna, recs, prev_dna
