"""Mock Health Storage implementation for isolated unit tests without DB."""

from findna.features.health.storage import HealthStorage


class MockHealthStorage(HealthStorage):
    """In-memory mock storage for testing health check endpoints and business logic."""

    def __init__(self, is_connected: bool = True, latency_ms: float = 0.5) -> None:
        self.is_connected = is_connected
        self.latency_ms = latency_ms

    async def check_database_health(self) -> tuple[bool, float]:
        return self.is_connected, self.latency_ms
