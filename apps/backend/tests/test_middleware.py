"""Tests for Platform Middleware (Correlation ID & Response Timing)."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_middleware_generates_correlation_id(test_client: AsyncClient) -> None:
    """Verifies that requests without X-Correlation-ID receive a generated UUID."""
    response = await test_client.get("/api/v1/health")

    assert response.status_code == 200
    corr_id = response.headers.get("X-Correlation-ID")
    assert corr_id is not None
    assert len(corr_id) > 10


@pytest.mark.asyncio
async def test_middleware_preserves_client_correlation_id(test_client: AsyncClient) -> None:
    """Verifies that an incoming X-Correlation-ID header is preserved in the response."""
    custom_id = "test-custom-trace-uuid-12345"
    response = await test_client.get(
        "/api/v1/health",
        headers={"X-Correlation-ID": custom_id},
    )

    assert response.status_code == 200
    assert response.headers.get("X-Correlation-ID") == custom_id


@pytest.mark.asyncio
async def test_middleware_response_time_header(test_client: AsyncClient) -> None:
    """Verifies X-Response-Time-Ms header is present and positive."""
    response = await test_client.get("/api/v1/health")

    assert response.status_code == 200
    res_time_header = response.headers.get("X-Response-Time-Ms")
    assert res_time_header is not None
    res_time = float(res_time_header)
    assert res_time >= 0.0
