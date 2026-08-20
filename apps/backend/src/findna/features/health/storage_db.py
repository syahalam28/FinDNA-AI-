"""SQL database adapter implementing HealthStorage using SQLAlchemy async engine."""

import time

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine

from findna.features.health.storage import HealthStorage
from findna.platform.logging import get_logger

logger = get_logger(__name__)


class SqlHealthStorage(HealthStorage):
    """Production health storage checking real database connectivity."""

    def __init__(self, engine: AsyncEngine) -> None:
        self.engine = engine

    async def check_database_health(self) -> tuple[bool, float]:
        start = time.perf_counter()
        try:
            async with self.engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return True, latency_ms
        except Exception as exc:  # noqa: BLE001
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            logger.error(
                f"Database health check failed: {exc}",
                extra={"error": str(exc), "duration_ms": latency_ms},
            )
            return False, latency_ms
