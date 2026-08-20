"""Tests for Health Feature slice (Unit & Integration)."""

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine

from findna.features.health.logic import evaluate_system_health
from findna.features.health.router import create_health_router
from findna.features.health.schemas import DatabaseStatusEnum, HealthStatusEnum
from findna.features.health.service import HealthService
from findna.features.health.storage_db import SqlHealthStorage
from findna.features.health.storage_mock import MockHealthStorage
from findna.platform.config import Settings
from findna.platform.server import create_app


def test_pure_logic_health_evaluation_healthy() -> None:
    """Tests evaluate_system_health pure transformation for healthy status."""
    res = evaluate_system_health(
        db_connected=True,
        db_latency_ms=1.5,
        version="1.0.0",
        environment="development",
    )
    assert res.status == HealthStatusEnum.HEALTHY
    assert res.database.status == DatabaseStatusEnum.CONNECTED
    assert res.database.latency_ms == 1.5
    assert res.version == "1.0.0"
    assert res.environment == "development"


def test_pure_logic_health_evaluation_unhealthy() -> None:
    """Tests evaluate_system_health pure transformation for disconnected database."""
    res = evaluate_system_health(
        db_connected=False,
        db_latency_ms=10.0,
        version="1.0.0",
        environment="production",
    )
    assert res.status == HealthStatusEnum.UNHEALTHY
    assert res.database.status == DatabaseStatusEnum.DISCONNECTED
    assert res.database.latency_ms == 10.0
    assert res.environment == "production"


@pytest.mark.asyncio
async def test_health_service_orchestration() -> None:
    """Tests HealthService with MockHealthStorage."""
    mock_storage = MockHealthStorage(is_connected=True, latency_ms=0.85)
    service = HealthService(mock_storage, version="2.0.0", environment="staging")

    res = await service.get_system_health()
    assert res.status == HealthStatusEnum.HEALTHY
    assert res.database.status == DatabaseStatusEnum.CONNECTED
    assert res.database.latency_ms == 0.85
    assert res.version == "2.0.0"
    assert res.environment == "staging"


@pytest.mark.asyncio
async def test_health_endpoint_mock_storage(test_client: AsyncClient) -> None:
    """Tests /api/v1/health endpoint with test client."""
    response = await test_client.get("/api/v1/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"]["status"] == "connected"
    assert "timestamp" in data
    assert response.headers.get("X-Correlation-ID") is not None
    assert response.headers.get("X-Response-Time-Ms") is not None


@pytest.mark.asyncio
async def test_health_endpoint_real_db_storage(
    test_settings: Settings,
    test_engine: AsyncEngine,
) -> None:
    """Integration test: /api/v1/health endpoint with real SqlHealthStorage."""
    app = create_app(settings=test_settings, engine=test_engine)
    sql_storage = SqlHealthStorage(engine=test_engine)
    service = HealthService(
        sql_storage, version=test_settings.app_version, environment=test_settings.environment
    )
    app.include_router(create_health_router(service))

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        response = await client.get("/api/v1/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["database"]["status"] == "connected"
        assert data["database"]["latency_ms"] >= 0.0
