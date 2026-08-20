"""Storage interface protocol for Health subsystem."""

from typing import Protocol


class HealthStorage(Protocol):
    """Abstract interface for health and subsystem connectivity checks."""

    async def check_database_health(self) -> tuple[bool, float]:
        """
        Pings database and measures latency.

        Returns:
            tuple[bool, float]: (is_connected, latency_ms)
        """
        ...
