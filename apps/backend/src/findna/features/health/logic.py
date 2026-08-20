"""Pure business logic calculations and evaluations for Health evaluation."""

from findna.features.health.schemas import (
    DatabaseHealth,
    DatabaseStatusEnum,
    HealthStatusEnum,
    SystemHealthResponse,
)


def evaluate_system_health(
    db_connected: bool,
    db_latency_ms: float,
    version: str,
    environment: str,
) -> SystemHealthResponse:
    """
    Pure transformation evaluating database connectivity and latency into a system health model.

    Args:
        db_connected: Whether database ping succeeded.
        db_latency_ms: Measured round-trip ping time in ms.
        version: Application semantic version string.
        environment: Current environment (development, staging, production).

    Returns:
        SystemHealthResponse: Validated Pydantic response model.
    """
    if db_connected:
        db_status = DatabaseStatusEnum.CONNECTED
        system_status = HealthStatusEnum.HEALTHY
    else:
        db_status = DatabaseStatusEnum.DISCONNECTED
        system_status = HealthStatusEnum.UNHEALTHY

    return SystemHealthResponse(
        status=system_status,
        version=version,
        database=DatabaseHealth(status=db_status, latency_ms=db_latency_ms),
        environment=environment,
    )
