"""
End-to-End Integration Tests for FinDNA AI Platform.

Verifies the complete full assessment lifecycle against real SQLite persistence:
1. Health Check (/api/v1/health)
2. Assessment Session Start (/api/v1/assessment/start)
3. Micro-Telemetry Ingestion (/api/v1/assessment/telemetry)
4. Assessment Submission across 4 Missions (/api/v1/assessment/submit)
5. Financial DNA Profile Retrieval (/api/v1/dna/{sessionId})
6. Product Recommendations Matchmaking (/api/v1/recommendations/{sessionId})
7. Real-Time AI Financial Coach SSE Streaming (/api/v1/coach/chat)
8. RM Client Roster & AI Briefing Pack Generation (/api/v1/rm/clients & /api/v1/rm/client/{userId}/brief)
"""

import uuid
from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from sqlalchemy.pool import StaticPool

from findna.main import build_application
from findna.platform.config import Settings
from findna.platform.database import Base
from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.missions import (
    BudgetAllocation,
    DelayedChoiceRecord,
    MarketActionRecord,
    Mission1Payload,
    Mission2Payload,
    Mission3Payload,
    Mission4Payload,
)


@pytest_asyncio.fixture
async def e2e_engine() -> AsyncGenerator[AsyncEngine, None]:
    """Isolated SQLite engine for E2E testing with StaticPool for in-memory persistence."""
    test_db_url = "sqlite+aiosqlite:///:memory:"
    engine = create_async_engine(
        test_db_url,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def e2e_client(e2e_engine: AsyncEngine) -> AsyncGenerator[AsyncClient, None]:
    """FastAPI TestClient wired with the complete platform and SQLite storage."""
    settings = Settings(
        app_name="FinDNA AI E2E Test",
        app_version="1.0.0-test",
        environment="test",
        debug=True,
        database_url="sqlite+aiosqlite:///:memory:",
    )
    # Build complete app instance with injected engine
    app = build_application(settings=settings, engine=e2e_engine)

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        yield client


@pytest.mark.asyncio
async def test_full_assessment_flow_calculated_strategist(e2e_client: AsyncClient) -> None:
    """
    Executes the entire end-to-end journey for a Calculated Strategist user:
    1. Health check
    2. Start assessment
    3. Ingest telemetry events
    4. Submit all 4 missions
    5. Query Financial DNA profile
    6. Query CIMB product recommendations
    7. Stream AI coach SSE response
    8. Query RM client roster and generate AI briefing pack
    """
    user_id = f"usr_e2e_{uuid.uuid4().hex[:8]}"
    user_name = "Farah Nadia"

    # -------------------------------------------------------------
    # 1. Health Check
    # -------------------------------------------------------------
    health_res = await e2e_client.get("/api/v1/health")
    assert health_res.status_code == 200
    health_data = health_res.json()
    assert health_data["status"] == "healthy"
    assert health_data["database"]["status"] == "connected"
    assert health_data["version"] == "1.0.0-test"

    # -------------------------------------------------------------
    # 2. Assessment Session Start
    # -------------------------------------------------------------
    start_payload = {"user_id": user_id, "user_name": user_name}
    start_res = await e2e_client.post("/api/v1/assessment/start", json=start_payload)
    assert start_res.status_code == 201
    start_data = start_res.json()
    assert "session_id" in start_data
    session_id = start_data["session_id"]
    assert start_data["user_id"] == user_id
    assert len(start_data["missions"]) == 4

    # -------------------------------------------------------------
    # 3. Telemetry Ingestion (Micro-Telemetry Stream)
    # -------------------------------------------------------------
    telemetry_events = [
        {
            "session_id": session_id,
            "mission_id": "mission_1",
            "event_type": "hover_switch",
            "latency_ms": 420,
            "payload": {"from": "option_a_guaranteed", "to": "option_b_gamble"},
        },
        {
            "session_id": session_id,
            "mission_id": "mission_2",
            "event_type": "price_drop_reaction",
            "latency_ms": 1850,
            "payload": {"drawdown_pct": -25.0, "decision": "hold"},
        },
        {
            "session_id": session_id,
            "mission_id": "mission_4",
            "event_type": "budget_slider_change",
            "latency_ms": 3100,
            "payload": {"category": "investments", "value": 25.0},
        },
    ]

    for event in telemetry_events:
        tel_res = await e2e_client.post("/api/v1/assessment/telemetry", json=event)
        assert tel_res.status_code == 202
        assert tel_res.json()["status"] == "acknowledged"

    # -------------------------------------------------------------
    # 4. Submit 4 Missions (Gamified Assessment Completion)
    # -------------------------------------------------------------
    submission_payload = {
        "session_id": session_id,
        "user_id": user_id,
        "mission_1": Mission1Payload(
            round_1_choice="option_b_gamble",
            round_2_choice="option_b_gamble_loss",
            round_3_accepted_ratios=[1.25, 1.5, 2.0],
            total_latency_ms=1400,
            hover_switches=1,
        ).model_dump(mode="json"),
        "mission_2": Mission2Payload(
            actions=[
                MarketActionRecord(
                    action_type="hold", drawdown_pct=-10.0, timestamp_offset_ms=1000
                ),
                MarketActionRecord(
                    action_type="buy_dip", drawdown_pct=-35.0, timestamp_offset_ms=3500
                ),
                MarketActionRecord(
                    action_type="hold", drawdown_pct=-38.0, timestamp_offset_ms=5000
                ),
            ],
            final_portfolio_val=13200.0,
            panic_sold_at_pct=None,
            total_latency_ms=5500,
            jitter_clicks=0,
        ).model_dump(mode="json"),
        "mission_3": Mission3Payload(
            choices=[
                DelayedChoiceRecord(
                    delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="delayed"
                ),
            ],
            total_dwell_time_ms=14000,
        ).model_dump(mode="json"),
        "mission_4": Mission4Payload(
            allocation=BudgetAllocation(
                needs_pct=50.0,
                wants_pct=20.0,
                savings_pct=10.0,
                investments_pct=20.0,
            ),
            shock_handling_strategy="emergency_cash",
            remaining_emergency_fund=2800.0,
            total_latency_ms=6200,
        ).model_dump(mode="json"),
    }

    submit_res = await e2e_client.post("/api/v1/assessment/submit", json=submission_payload)
    assert submit_res.status_code == 200
    dna_data = submit_res.json()

    assert dna_data["session_id"] == session_id
    assert dna_data["user_id"] == user_id
    assert dna_data["archetype"] == ArchetypeEnum.CALCULATED_STRATEGIST.value
    assert "radar_scores" in dna_data
    radar = dna_data["radar_scores"]
    assert radar["risk_appetite"] >= 70.0
    assert radar["financial_discipline"] >= 80.0
    assert len(dna_data["key_strengths"]) >= 2
    assert len(dna_data["potential_blindspots"]) >= 2
    assert dna_data["suitability_risk_tier"] in {
        RiskLevelEnum.GROWTH.value,
        RiskLevelEnum.AGGRESSIVE.value,
    }

    # -------------------------------------------------------------
    # 5. Financial DNA Profile Retrieval
    # -------------------------------------------------------------
    dna_get_res = await e2e_client.get(f"/api/v1/dna/{session_id}")
    assert dna_get_res.status_code == 200
    retrieved_dna = dna_get_res.json()
    assert retrieved_dna["session_id"] == session_id
    assert retrieved_dna["archetype"] == ArchetypeEnum.CALCULATED_STRATEGIST.value
    assert retrieved_dna["dna_summary"] is not None

    # -------------------------------------------------------------
    # 6. CIMB Product Recommendations Matching
    # -------------------------------------------------------------
    rec_res = await e2e_client.get(f"/api/v1/recommendations/{session_id}")
    assert rec_res.status_code == 200
    rec_data = rec_res.json()
    assert rec_data["session_id"] == session_id
    assert len(rec_data["recommendations"]) >= 3

    top_rec = rec_data["recommendations"][0]
    assert top_rec["match_score"] >= 70.0
    assert top_rec["regulatory_suitability_passed"] is True
    assert top_rec["cimb_product_url"].startswith("http")

    # -------------------------------------------------------------
    # 7. AI Financial Coach SSE Streaming
    # -------------------------------------------------------------
    coach_chat_payload = {
        "session_id": session_id,
        "message": "Based on my Financial DNA, should I invest in growth unit trusts?",
        "conversation_history": [],
    }

    coach_res = await e2e_client.post("/api/v1/coach/chat", json=coach_chat_payload)
    assert coach_res.status_code == 200
    assert "text/event-stream" in coach_res.headers.get("content-type", "")

    sse_text = coach_res.text
    assert "event: start" in sse_text
    assert "event: token" in sse_text
    assert "event: suggestion" in sse_text
    assert "event: done" in sse_text

    # -------------------------------------------------------------
    # 8. Relationship Manager (RM) Client Roster & Brief Pack
    # -------------------------------------------------------------
    # Query RM roster
    roster_res = await e2e_client.get("/api/v1/rm/clients?search=Farah")
    assert roster_res.status_code == 200
    roster_data = roster_res.json()
    assert roster_data["total"] >= 1
    client_entry = next((c for c in roster_data["clients"] if c["user_id"] == user_id), None)
    assert client_entry is not None
    assert client_entry["user_name"] == user_name
    assert client_entry["archetype"] == ArchetypeEnum.CALCULATED_STRATEGIST.value

    # Generate RM AI Consultation Briefing Pack
    brief_res = await e2e_client.get(f"/api/v1/rm/client/{user_id}/brief")
    assert brief_res.status_code == 200
    brief_data = brief_res.json()
    assert brief_data["user_id"] == user_id
    assert brief_data["user_name"] == user_name
    assert brief_data["archetype"] == ArchetypeEnum.CALCULATED_STRATEGIST.value
    assert len(brief_data["recommended_talking_points"]) >= 3
    assert len(brief_data["psychological_framing_advice"]) > 0
    assert len(brief_data["compliance_suitability_notes"]) > 0
    assert len(brief_data["executive_summary"]) > 0


@pytest.mark.asyncio
async def test_full_assessment_flow_cautious_preserver(e2e_client: AsyncClient) -> None:
    """
    Executes the complete journey for a Cautious Preserver user who sells during market crash:
    - Guaranteed gains chosen, gamble loss avoided
    - Panic sells at -10% drop with high jitter clicks
    - Instant reward preference over delayed compounding
    - Cash-heavy budget allocation
    Verifies that the platform correctly classifies them as Cautious Preserver and recommends conservative products.
    """
    user_id = f"usr_e2e_cautious_{uuid.uuid4().hex[:8]}"
    user_name = "Lim Wei Keat"

    # 1. Start Assessment
    start_res = await e2e_client.post(
        "/api/v1/assessment/start",
        json={"user_id": user_id, "user_name": user_name},
    )
    assert start_res.status_code == 201
    session_id = start_res.json()["session_id"]

    # 2. Ingest Panic Telemetry
    await e2e_client.post(
        "/api/v1/assessment/telemetry",
        json={
            "session_id": session_id,
            "mission_id": "mission_2",
            "event_type": "jitter_click",
            "latency_ms": 320,
            "payload": {"rapid_clicks": 6},
        },
    )

    # 3. Submit Cautious & Panic Choices
    submission_payload = {
        "session_id": session_id,
        "user_id": user_id,
        "mission_1": Mission1Payload(
            round_1_choice="option_a_guaranteed",
            round_2_choice="option_a_guaranteed_loss",
            round_3_accepted_ratios=[],
            total_latency_ms=7500,
            hover_switches=4,
        ).model_dump(mode="json"),
        "mission_2": Mission2Payload(
            actions=[
                MarketActionRecord(
                    action_type="panic_sell", drawdown_pct=-10.0, timestamp_offset_ms=1200
                ),
            ],
            final_portfolio_val=8800.0,
            panic_sold_at_pct=-10.0,
            total_latency_ms=2200,
            jitter_clicks=5,
        ).model_dump(mode="json"),
        "mission_3": Mission3Payload(
            choices=[
                DelayedChoiceRecord(
                    delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="instant"
                ),
                DelayedChoiceRecord(
                    delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="instant"
                ),
                DelayedChoiceRecord(
                    delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="instant"
                ),
                DelayedChoiceRecord(
                    delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="instant"
                ),
            ],
            total_dwell_time_ms=3500,
        ).model_dump(mode="json"),
        "mission_4": Mission4Payload(
            allocation=BudgetAllocation(
                needs_pct=50.0,
                wants_pct=10.0,
                savings_pct=38.0,
                investments_pct=2.0,
            ),
            shock_handling_strategy="emergency_cash",
            remaining_emergency_fund=3000.0,
            total_latency_ms=4500,
        ).model_dump(mode="json"),
    }

    submit_res = await e2e_client.post("/api/v1/assessment/submit", json=submission_payload)
    assert submit_res.status_code == 200
    dna_data = submit_res.json()

    assert dna_data["archetype"] == ArchetypeEnum.CAUTIOUS_PRESERVER.value
    assert dna_data["suitability_risk_tier"] in {
        RiskLevelEnum.CONSERVATIVE.value,
        RiskLevelEnum.MODERATE.value,
    }
    radar = dna_data["radar_scores"]
    assert radar["risk_appetite"] <= 40.0
    assert radar["loss_aversion"] >= 65.0

    # 4. Product recommendations should prioritize capital preservation & fixed income
    rec_res = await e2e_client.get(f"/api/v1/recommendations/{session_id}")
    assert rec_res.status_code == 200
    recs = rec_res.json()["recommendations"]
    assert len(recs) >= 1
    # Top recommendation should have conservative or moderate risk level
    assert recs[0]["risk_level"] in {RiskLevelEnum.CONSERVATIVE.value, RiskLevelEnum.MODERATE.value}


@pytest.mark.asyncio
async def test_e2e_error_handling_and_validation(e2e_client: AsyncClient) -> None:
    """Verifies standard RFC 7807 problem details across invalid requests."""
    # 1. Non-existent DNA session
    dna_res = await e2e_client.get("/api/v1/dna/ses_non_existent_99999")
    assert dna_res.status_code == 404
    dna_err = dna_res.json()
    assert dna_err["status"] == 404
    assert "not found" in dna_err["title"].lower()

    # 2. Non-existent recommendations session
    rec_res = await e2e_client.get("/api/v1/recommendations/ses_non_existent_99999")
    assert rec_res.status_code == 404
    rec_err = rec_res.json()
    assert rec_err["status"] == 404

    # 3. Non-existent RM client brief
    rm_res = await e2e_client.get("/api/v1/rm/client/usr_non_existent_99999/brief")
    assert rm_res.status_code == 404
    rm_err = rm_res.json()
    assert rm_err["status"] == 404

    # 4. Invalid assessment start payload (empty body)
    bad_start = await e2e_client.post("/api/v1/assessment/start", json={})
    assert bad_start.status_code in {400, 422}
