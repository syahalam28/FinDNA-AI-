"""Unit tests for AI Coach service and SSE streaming router."""

from datetime import UTC, datetime

import pytest
from httpx import ASGITransport, AsyncClient

from findna.features.agents.base import DeterministicFallbackLLMClient
from findna.features.agents.coach_agent import CoachAgent
from findna.features.coach.router import create_coach_router
from findna.features.coach.service import CoachService
from findna.features.coach.storage_mock import InMemoryCoachStorage
from findna.platform.server import create_app
from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.coach import CoachChatRequest
from findna.schemas.dna import FinancialDNAResult, PsychometricScores


@pytest.fixture
def sample_dna() -> FinancialDNAResult:
    return FinancialDNAResult(
        session_id="ses_coach_test",
        user_id="usr_coach_test",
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
async def test_coach_service_stream(sample_dna: FinancialDNAResult) -> None:
    storage = InMemoryCoachStorage(dna=sample_dna)
    agent = CoachAgent(llm_client=DeterministicFallbackLLMClient())
    service = CoachService(storage=storage, coach_agent=agent)

    req = CoachChatRequest(
        session_id="ses_coach_test",
        message="What is my biggest strength?",
        conversation_history=[],
    )

    chunks: list[str] = []
    async for chunk in service.stream_chat(req):
        chunks.append(chunk)

    assert len(chunks) >= 4
    assert len(storage.messages) == 1
    assert storage.messages[0]["content"] == "What is my biggest strength?"


@pytest.mark.asyncio
async def test_coach_http_stream_endpoint(sample_dna: FinancialDNAResult) -> None:
    storage = InMemoryCoachStorage(dna=sample_dna)
    agent = CoachAgent(llm_client=DeterministicFallbackLLMClient())
    service = CoachService(storage=storage, coach_agent=agent)
    app = create_app()
    app.include_router(create_coach_router(service))

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.post(
            "/api/v1/coach/chat",
            json={
                "session_id": "ses_coach_test",
                "message": "Hello coach!",
                "conversation_history": [],
            },
        )
        assert res.status_code == 200
        assert "text/event-stream" in res.headers["content-type"]
        body = res.text
        assert "event: start" in body
        assert "event: token" in body
        assert "event: suggestion" in body
        assert "event: done" in body
