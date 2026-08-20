"""Health Service Layer orchestrating dependency fetch -> pure logic -> response."""

import time

from findna.features.health.logic import evaluate_system_health
from findna.features.health.schemas import SystemHealthResponse
from findna.features.health.storage import HealthStorage
from findna.platform.logging import get_logger

logger = get_logger(__name__)


class HealthService:
    """Service handling health checks following 3-step testability pattern."""

    def __init__(
        self,
        storage: HealthStorage,
        version: str = "1.0.0",
        environment: str = "development",
    ) -> None:
        self.storage = storage
        self.version = version
        self.environment = environment

    async def get_system_health(self) -> SystemHealthResponse:
        """
        Orchestrates system health evaluation:
        1. Fetch dependencies (ping database via storage adapter)
        2. Pure logic evaluation
        3. Return validated response model
        """
        start_time = time.perf_counter()
        logger.info("Executing system health check", extra={"operation": "health_check_start"})

        # 1. Fetch I/O
        db_connected, db_latency = await self.storage.check_database_health()

        # 2. Pure logic
        result = evaluate_system_health(
            db_connected=db_connected,
            db_latency_ms=db_latency,
            version=self.version,
            environment=self.environment,
        )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Health check completed: status={result.status}",
            extra={
                "operation": "health_check_complete",
                "duration_ms": duration_ms,
                "status": result.status,
            },
        )
        return result
