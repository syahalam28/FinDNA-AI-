"""
SQLAlchemy Async Database Adapter for Coach Storage.
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker

from findna.features.coach.storage import CoachStorage
from findna.features.dna.storage_db import SqlDNAStorage
from findna.features.recommendations.storage_db import SqlRecommendationsStorage
from findna.platform.logging import get_logger
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation
from findna.storage.models import AssessmentSessionModel, ChatMessageModel

logger = get_logger(__name__)


class SqlCoachStorage(CoachStorage):
    """Production database adapter implementing CoachStorage."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine
        self.session_factory = async_sessionmaker(engine, expire_on_commit=False)
        self.dna_storage = SqlDNAStorage(engine)
        self.recommendations_storage = SqlRecommendationsStorage(engine)

    async def get_session_context(
        self,
        session_id: str,
    ) -> tuple[FinancialDNAResult | None, list[ProductRecommendation]]:
        dna = await self.dna_storage.get_dna_by_session_id(session_id)
        recs_resp = await self.recommendations_storage.get_recommendations_for_session(session_id)
        recs = recs_resp.recommendations if recs_resp else []
        return dna, recs

    async def save_chat_message(
        self,
        session_id: str,
        sender: str,
        content: str,
    ) -> None:
        async with self.session_factory() as session, session.begin():
            sess_stmt = select(AssessmentSessionModel).where(
                AssessmentSessionModel.id == session_id
            )
            sess_res = await session.execute(sess_stmt)
            assessment_session = sess_res.scalar_one_or_none()
            user_id = assessment_session.user_id if assessment_session else "unknown_user"

            msg = ChatMessageModel(
                session_id=session_id,
                user_id=user_id,
                sender_role=sender,
                content=content,
            )
            session.add(msg)
