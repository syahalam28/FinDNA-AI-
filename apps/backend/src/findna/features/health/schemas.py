"""Health Check Schemas matching OpenAPI & RFC 7807 specifications."""

from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class HealthStatusEnum(StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"


class DatabaseStatusEnum(StrEnum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    ERROR = "error"


class DatabaseHealth(BaseModel):
    model_config = ConfigDict(frozen=True)

    status: DatabaseStatusEnum = Field(..., description="Database connection health")
    latency_ms: float = Field(default=0.0, description="Ping query latency in milliseconds")


class SystemHealthResponse(BaseModel):
    model_config = ConfigDict(frozen=True)

    status: HealthStatusEnum = Field(..., description="Overall system health status")
    version: str = Field(..., description="Application semantic version")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(UTC), description="Server UTC timestamp"
    )
    database: DatabaseHealth = Field(..., description="Database subsystem health")
    environment: str = Field(
        ..., description="Deployment environment (development, staging, production)"
    )
