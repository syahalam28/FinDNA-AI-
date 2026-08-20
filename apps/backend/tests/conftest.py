"""Pytest Configuration and Shared Test Fixtures."""

from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from findna.features.health.router import create_health_router
from findna.features.health.service import HealthService
from findna.features.health.storage_mock import MockHealthStorage
from findna.platform.config import Settings
from findna.platform.database import Base
from findna.platform.server import create_app


@pytest.fixture
def test_settings() -> Settings:
    """Returns isolated test settings with in-memory SQLite database."""
    return Settings(
        app_name="FinDNA AI Backend Test",
        app_version="1.0.0-test",
        environment="test",
        debug=True,
        database_url="sqlite+aiosqlite:///:memory:",
    )


@pytest_asyncio.fixture
async def test_engine() -> AsyncGenerator[AsyncEngine, None]:
    """Provides an isolated in-memory SQLite engine for testing."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine
    await engine.dispose()


@pytest.fixture
def mock_health_storage() -> MockHealthStorage:
    """Returns an in-memory mock health storage."""
    return MockHealthStorage(is_connected=True, latency_ms=0.42)


@pytest_asyncio.fixture
async def test_client(
    test_settings: Settings,
    mock_health_storage: MockHealthStorage,
) -> AsyncGenerator[AsyncClient, None]:
    """Provides an AsyncClient connected to the FastAPI app with mocked health storage."""
    app = create_app(settings=test_settings, engine=None)

    health_service = HealthService(
        storage=mock_health_storage,
        version=test_settings.app_version,
        environment=test_settings.environment,
    )
    app.include_router(create_health_router(health_service))

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        yield client
