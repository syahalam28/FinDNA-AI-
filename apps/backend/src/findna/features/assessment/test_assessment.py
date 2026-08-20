"""Unit tests for Assessment feature service and router."""

import pytest
from httpx import ASGITransport, AsyncClient

from findna.features.agents.base import DeterministicFallbackLLMClient
from findna.features.agents.pipeline import FinancialDNAPipeline
from findna.features.assessment.router import create_assessment_router
from findna.features.assessment.service import AssessmentService
from findna.features.assessment.storage_mock import InMemoryAssessmentStorage
from findna.platform.server import create_app
from findna.schemas.assessment import AssessmentStartRequest, TelemetryEvent
from findna.schemas.base import ArchetypeEnum
from findna.schemas.missions import (
    AssessmentSubmissionRequest,
    BudgetAllocation,
    DelayedChoiceRecord,
    MarketActionRecord,
    Mission1Payload,
    Mission2Payload,
    Mission3Payload,
    Mission4Payload,
)


@pytest.fixture
def assessment_service() -> AssessmentService:
    storage = InMemoryAssessmentStorage()
    pipeline = FinancialDNAPipeline(llm_client=DeterministicFallbackLLMClient())
    return AssessmentService(storage=storage, pipeline=pipeline)


@pytest.fixture
def sample_submission() -> AssessmentSubmissionRequest:
    return AssessmentSubmissionRequest(
        session_id="ses_123",
        user_id="usr_456",
        mission_1=Mission1Payload(
            round_1_choice="option_b_gamble",
            round_2_choice="option_b_gamble_loss",
            round_3_accepted_ratios=[1.25, 1.5],
            total_latency_ms=1200,
            hover_switches=1,
        ),
        mission_2=Mission2Payload(
            actions=[
                MarketActionRecord(
                    action_type="buy_dip", drawdown_pct=-35.0, timestamp_offset_ms=2000
                )
            ],
            final_portfolio_val=12500.0,
            panic_sold_at_pct=None,
            total_latency_ms=4000,
            jitter_clicks=0,
        ),
        mission_3=Mission3Payload(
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
            total_dwell_time_ms=12000,
        ),
        mission_4=Mission4Payload(
            allocation=BudgetAllocation(
                needs_pct=50.0, wants_pct=20.0, savings_pct=10.0, investments_pct=20.0
            ),
            shock_handling_strategy="emergency_cash",
            remaining_emergency_fund=2500.0,
            total_latency_ms=5000,
        ),
    )


@pytest.mark.asyncio
async def test_start_assessment(assessment_service: AssessmentService) -> None:
    req = AssessmentStartRequest(user_id="usr_001", user_name="Alex Tan")
    resp = await assessment_service.start_assessment(req)
    assert resp.session_id.startswith("ses_")
    assert resp.user_id == "usr_001"
    assert len(resp.missions) == 4


@pytest.mark.asyncio
async def test_telemetry_and_submit_lifecycle(
    assessment_service: AssessmentService,
    sample_submission: AssessmentSubmissionRequest,
) -> None:
    # 1. Start
    start_resp = await assessment_service.start_assessment(
        AssessmentStartRequest(user_id=sample_submission.user_id, user_name="Alex Tan")
    )
    s_id = start_resp.session_id

    # 2. Ingest Telemetry
    event = TelemetryEvent(
        session_id=s_id,
        mission_id="mission_1",
        event_type="hover_switch",
        latency_ms=500,
        payload={"from": "a", "to": "b"},
    )
    ingest_resp = await assessment_service.ingest_telemetry(event)
    assert ingest_resp.status == "acknowledged"

    # 3. Submit
    sub = sample_submission.model_copy(update={"session_id": s_id})
    dna_result = await assessment_service.submit_assessment(sub)
    assert dna_result.session_id == s_id
    assert dna_result.archetype == ArchetypeEnum.CALCULATED_STRATEGIST


@pytest.mark.asyncio
async def test_assessment_http_endpoints(
    assessment_service: AssessmentService,
    sample_submission: AssessmentSubmissionRequest,
) -> None:
    app = create_app()
    router = create_assessment_router(assessment_service)
    app.include_router(router)

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Start
        start_res = await client.post(
            "/api/v1/assessment/start",
            json={"user_id": "usr_http", "user_name": "HTTP Client"},
        )
        assert start_res.status_code == 201
        session_id = start_res.json()["session_id"]

        # Telemetry
        tel_res = await client.post(
            "/api/v1/assessment/telemetry",
            json={
                "session_id": session_id,
                "mission_id": "mission_2",
                "event_type": "jitter_click",
                "latency_ms": 200,
                "payload": {},
            },
        )
        assert tel_res.status_code == 202

        # Submit
        sub_payload = sample_submission.model_dump(mode="json")
        sub_payload["session_id"] = session_id
        sub_payload["user_id"] = "usr_http"
        submit_res = await client.post("/api/v1/assessment/submit", json=sub_payload)
        assert submit_res.status_code == 200
        assert submit_res.json()["session_id"] == session_id
