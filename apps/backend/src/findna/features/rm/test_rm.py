"""Unit tests for Relationship Manager (RM) portal service and router."""

from datetime import UTC, datetime

import pytest
from httpx import ASGITransport, AsyncClient

from findna.features.agents.base import DeterministicFallbackLLMClient
from findna.features.rm.router import create_rm_router
from findna.features.rm.service import RMService
from findna.features.rm.storage_mock import InMemoryRMStorage
from findna.platform.server import create_app
from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult, PsychometricScores
from findna.schemas.rm import ClientSummary


@pytest.fixture
def sample_dna() -> FinancialDNAResult:
    return FinancialDNAResult(
        session_id="ses_rm_123",
        user_id="usr_rm_001",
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
async def test_rm_service_list_clients() -> None:
    clients = [
        ClientSummary(
            user_id="usr_1",
            user_name="Alice Wong",
            session_id="ses_1",
            archetype=ArchetypeEnum.CALCULATED_STRATEGIST,
            suitability_risk_tier=RiskLevelEnum.GROWTH,
            risk_appetite=85.0,
            emotional_resilience=70.0,
            behavioral_drift_flag=False,
            completed_at=datetime.now(UTC),
        ),
        ClientSummary(
            user_id="usr_2",
            user_name="Bob Lee",
            session_id="ses_2",
            archetype=ArchetypeEnum.CAUTIOUS_PRESERVER,
            suitability_risk_tier=RiskLevelEnum.CONSERVATIVE,
            risk_appetite=30.0,
            emotional_resilience=40.0,
            behavioral_drift_flag=True,
            completed_at=datetime.now(UTC),
        ),
    ]
    storage = InMemoryRMStorage(clients=clients)
    service = RMService(storage=storage, llm_client=DeterministicFallbackLLMClient())

    resp = await service.list_clients(search="Alice")
    assert resp.total == 1
    assert resp.clients[0].user_name == "Alice Wong"

    arch_resp = await service.list_clients(archetype=ArchetypeEnum.CAUTIOUS_PRESERVER)
    assert arch_resp.total == 1
    assert arch_resp.clients[0].user_name == "Bob Lee"


@pytest.mark.asyncio
async def test_rm_service_brief_pack(sample_dna: FinancialDNAResult) -> None:
    user_info = {"id": "usr_rm_001", "full_name": "Sarah Connor", "email": "sarah@cimb.com"}
    storage = InMemoryRMStorage(client_data_map={"usr_rm_001": (user_info, sample_dna, [], None)})
    service = RMService(storage=storage, llm_client=DeterministicFallbackLLMClient())

    brief = await service.get_client_brief_pack("usr_rm_001")
    assert brief.user_id == "usr_rm_001"
    assert brief.user_name == "Sarah Connor"
    assert len(brief.recommended_talking_points) >= 3
    assert len(brief.psychological_framing_advice) > 0
    assert len(brief.compliance_suitability_notes) > 0
    assert len(brief.executive_summary) > 0


@pytest.mark.asyncio
async def test_rm_http_endpoints(sample_dna: FinancialDNAResult) -> None:
    user_info = {"id": "usr_rm_001", "full_name": "Sarah Connor", "email": "sarah@cimb.com"}
    clients = [
        ClientSummary(
            user_id="usr_rm_001",
            user_name="Sarah Connor",
            session_id="ses_rm_123",
            archetype=ArchetypeEnum.CALCULATED_STRATEGIST,
            suitability_risk_tier=RiskLevelEnum.GROWTH,
            risk_appetite=75.0,
            emotional_resilience=70.0,
            behavioral_drift_flag=False,
            completed_at=datetime.now(UTC),
        )
    ]
    storage = InMemoryRMStorage(
        clients=clients,
        client_data_map={"usr_rm_001": (user_info, sample_dna, [], None)},
    )
    service = RMService(storage=storage, llm_client=DeterministicFallbackLLMClient())
    app = create_app()
    app.include_router(create_rm_router(service))

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        list_res = await client.get("/api/v1/rm/clients?limit=10&offset=0")
        assert list_res.status_code == 200
        assert list_res.json()["total"] == 1

        brief_res = await client.get("/api/v1/rm/client/usr_rm_001/brief")
        assert brief_res.status_code == 200
        assert brief_res.json()["user_name"] == "Sarah Connor"
        assert len(brief_res.json()["recommended_talking_points"]) >= 3
