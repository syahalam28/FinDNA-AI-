"""Tests for Database Engine, Session Factory, and Initialization."""

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine

from findna.platform.database import (
    get_engine,
    get_session_factory,
    init_db,
)


@pytest.mark.asyncio
async def test_get_engine_and_init_db() -> None:
    """Verifies that an async engine can be created and tables initialized."""
    engine = get_engine("sqlite+aiosqlite:///:memory:")
    assert isinstance(engine, AsyncEngine)

    await init_db(engine)

    async with engine.connect() as conn:
        result = await conn.execute(text("SELECT 1"))
        assert result.scalar() == 1

    await engine.dispose()


@pytest.mark.asyncio
async def test_session_factory() -> None:
    """Verifies sessionmaker creates working AsyncSession instances."""
    engine = get_engine("sqlite+aiosqlite:///:memory:")
    session_factory = get_session_factory(engine)

    async with session_factory() as session:
        result = await session.execute(text("SELECT 42"))
        assert result.scalar() == 42

    await engine.dispose()
