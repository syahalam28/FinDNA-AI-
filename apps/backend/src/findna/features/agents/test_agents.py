"""Unit tests for the 5-Agent Multi-Agent AI Pipeline and individual agents."""

import pytest

from findna.features.agents.base import (
    AgentPipelineContext,
    DeterministicFallbackLLMClient,
)
from findna.features.agents.observer_agent import ObserverAgent
from findna.features.agents.pipeline import FinancialDNAPipeline
from findna.schemas.assessment import TelemetryEvent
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
def sample_submission() -> AssessmentSubmissionRequest:
    return AssessmentSubmissionRequest(
        session_id="ses_test_123",
        user_id="usr_test_456",
        mission_1=Mission1Payload(
            round_1_choice="option_b_gamble",
            round_2_choice="option_b_gamble_loss",
            round_3_accepted_ratios=[1.25, 1.5, 2.0],
            total_latency_ms=1500,
            hover_switches=1,
        ),
        mission_2=Mission2Payload(
            actions=[
                MarketActionRecord(
                    action_type="hold", drawdown_pct=-10.0, timestamp_offset_ms=1000
                ),
                MarketActionRecord(
                    action_type="buy_dip", drawdown_pct=-35.0, timestamp_offset_ms=4000
                ),
            ],
            final_portfolio_val=13000.0,
            panic_sold_at_pct=None,
            total_latency_ms=5000,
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
            total_dwell_time_ms=15000,
        ),
        mission_4=Mission4Payload(
            allocation=BudgetAllocation(
                needs_pct=50.0,
                wants_pct=20.0,
                savings_pct=10.0,
                investments_pct=20.0,
            ),
            shock_handling_strategy="emergency_cash",
            remaining_emergency_fund=2800.0,
            total_latency_ms=6000,
        ),
    )


@pytest.fixture
def sample_telemetry() -> list[TelemetryEvent]:
    return [
        TelemetryEvent(
            session_id="ses_test_123",
            mission_id="mission_1",
            event_type="hover_switch",
            latency_ms=450,
            payload={"from": "option_a", "to": "option_b"},
        ),
        TelemetryEvent(
            session_id="ses_test_123",
            mission_id="mission_2",
            event_type="choice_selected",
            latency_ms=4000,
            payload={"action": "buy_dip"},
        ),
    ]


@pytest.mark.asyncio
async def test_observer_agent_aggregation(
    sample_submission: AssessmentSubmissionRequest, sample_telemetry: list[TelemetryEvent]
) -> None:
    observer = ObserverAgent()
    context = AgentPipelineContext(
        session_id=sample_submission.session_id,
        user_id=sample_submission.user_id,
        submission=sample_submission,
        raw_telemetry=sample_telemetry,
    )
    res = await observer.execute(context)
    assert res.cleaned_telemetry.total_hover_switches >= 2
    assert res.cleaned_telemetry.average_decision_latency_ms > 0.0
    assert len(res.execution_logs) == 1


@pytest.mark.asyncio
async def test_full_agent_pipeline_end_to_end(
    sample_submission: AssessmentSubmissionRequest,
    sample_telemetry: list[TelemetryEvent],
) -> None:
    pipeline = FinancialDNAPipeline(llm_client=DeterministicFallbackLLMClient())
    context = await pipeline.execute_pipeline(
        submission=sample_submission,
        raw_telemetry=sample_telemetry,
    )

    # Verify DNA result generated
    assert context.dna_result is not None
    assert context.dna_result.session_id == sample_submission.session_id
    assert context.dna_result.archetype == ArchetypeEnum.CALCULATED_STRATEGIST
    assert len(context.dna_result.key_strengths) >= 2
    assert len(context.dna_result.potential_blindspots) >= 2

    # Verify Recommendations generated
    assert len(context.recommendations) >= 3
    assert context.recommendations[0].match_score >= 70.0
    assert context.recommendations[0].regulatory_suitability_passed is True

    # Verify 4 logs from 4 agents
    assert len(context.execution_logs) == 4


@pytest.mark.asyncio
async def test_coach_agent_sse_streaming(sample_submission: AssessmentSubmissionRequest) -> None:
    pipeline = FinancialDNAPipeline(llm_client=DeterministicFallbackLLMClient())
    context = await pipeline.execute_pipeline(submission=sample_submission)

    coach = pipeline.coach
    chunks: list[str] = []
    async for chunk in coach.stream_coach_chat(
        session_id=context.session_id,
        user_message="How should I allocate my bonus?",
        dna=context.dna_result,
        recommendations=context.recommendations,
    ):
        chunks.append(chunk)

    assert len(chunks) >= 4
    # Check start event
    assert "event: start" in chunks[0]
    # Check token events
    assert any("event: token" in c for c in chunks)
    # Check suggestion event
    assert any("event: suggestion" in c for c in chunks)
    # Check done event
    assert "event: done" in chunks[-1]
