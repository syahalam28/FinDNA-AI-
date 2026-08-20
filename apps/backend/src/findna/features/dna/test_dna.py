"""Unit tests for Financial DNA feature service and router."""

from datetime import UTC, datetime

import pytest
from httpx import ASGITransport, AsyncClient

from findna.features.dna.router import create_dna_router
from findna.features.dna.service import DNAService
from findna.features.dna.storage_mock import InMemoryDNAStorage
from findna.platform.exceptions import NotFoundException
from findna.platform.server import create_app
from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult, PsychometricScores


@pytest.fixture
def sample_dna() -> FinancialDNAResult:
    return FinancialDNAResult(
        session_id="ses_dna_test",
        user_id="usr_dna_test",
        archetype=ArchetypeEnum.CALCULATED_STRATEGIST,
        archetype_tagline="Analytical, objective, and calculated in risk taking.",
        archetype_badge_url="/badges/calculated_strategist.svg",
        radar_scores=PsychometricScores(
            risk_appetite=75.0,
            loss_aversion=40.0,
            time_horizon=80.0,
            emotional_resilience=70.0,
            financial_discipline=85.0,
            market_confidence=75.0,
            cognitive_biases=[],
        ),
        dna_summary="Disciplined investor with clear strategic focus.",
        key_strengths=["Long-term compound patience", "High drawdown tolerance"],
        potential_blindspots=[
            "May over-analyze during rapid market shifts",
            "Under-allocation to liquid reserves",
        ],
        suitability_risk_tier=RiskLevelEnum.GROWTH,
        created_at=datetime.now(UTC),
    )


@pytest.mark.asyncio
async def test_dna_service_get_success(sample_dna: FinancialDNAResult) -> None:
    storage = InMemoryDNAStorage(profiles={"ses_dna_test": sample_dna})
    service = DNAService(storage=storage)
    res = await service.get_dna_profile("ses_dna_test")
    assert res.session_id == "ses_dna_test"
    assert res.archetype == ArchetypeEnum.CALCULATED_STRATEGIST


@pytest.mark.asyncio
async def test_dna_service_not_found() -> None:
    storage = InMemoryDNAStorage()
    service = DNAService(storage=storage)
    with pytest.raises(NotFoundException):
        await service.get_dna_profile("non_existent_session")


@pytest.mark.asyncio
async def test_dna_http_endpoint(sample_dna: FinancialDNAResult) -> None:
    storage = InMemoryDNAStorage(profiles={"ses_dna_test": sample_dna})
    service = DNAService(storage=storage)
    app = create_app()
    app.include_router(create_dna_router(service))

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.get("/api/v1/dna/ses_dna_test")
        assert res.status_code == 200
        assert res.json()["archetype"] == "The Calculated Strategist"

        not_found_res = await client.get("/api/v1/dna/ses_unknown")
        assert not_found_res.status_code == 404
        assert "application/json" in not_found_res.headers["content-type"]
        assert not_found_res.json()["status"] == 404
