"""Tests for RFC 7807 Problem Details and Exception Handling."""

import pytest
from fastapi import APIRouter
from httpx import ASGITransport, AsyncClient

from findna.platform.config import Settings
from findna.platform.exceptions import NotFoundException
from findna.platform.server import create_app


@pytest.mark.asyncio
async def test_rfc7807_not_found_exception(test_settings: Settings) -> None:
    """Verifies that NotFoundException produces an RFC 7807 response."""
    app = create_app(settings=test_settings)
    test_router = APIRouter(prefix="/test")

    @test_router.get("/not-found")
    async def trigger_not_found() -> None:
        raise NotFoundException(resource="AssessmentSession", identifier="ses_12345")

    app.include_router(test_router)

    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://testserver"
    ) as client:
        response = await client.get("/test/not-found")
        assert response.status_code == 404
        data = response.json()
        assert data["type"] == "https://errors.cimb.findna.ai/v1/not-found"
        assert data["title"] == "AssessmentSession Not Found"
        assert data["status"] == 404
        assert "ses_12345" in data["detail"]
        assert data["code"] == "ASSESSMENTSESSION_NOT_FOUND"
        assert data["correlation_id"] is not None
        assert "timestamp" in data


@pytest.mark.asyncio
async def test_rfc7807_validation_exception(test_settings: Settings) -> None:
    """Verifies that RequestValidationError produces an RFC 7807 response with errors list."""
    from pydantic import BaseModel, Field

    class SampleBody(BaseModel):
        required_num: int = Field(..., gt=0)

    app = create_app(settings=test_settings)
    test_router = APIRouter(prefix="/test")

    @test_router.post("/validate")
    async def trigger_val(body: SampleBody) -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(test_router)

    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://testserver"
    ) as client:
        response = await client.post("/test/validate", json={"required_num": -5})
        assert response.status_code == 422
        data = response.json()
        assert data["type"] == "https://errors.cimb.findna.ai/v1/validation-error"
        assert data["status"] == 422
        assert len(data["errors"]) > 0
        assert data["errors"][0]["field"] == "body.required_num"
