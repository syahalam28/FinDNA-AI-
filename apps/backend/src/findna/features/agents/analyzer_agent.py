"""
Agent 2: Analyzer Agent.
Calculates individual mission psychometric scores and behavioral parameters.
"""

from findna.features.agents.base import AgentPipelineContext
from findna.features.psychometrics.budgeting import calculate_mission_4_metrics
from findna.features.psychometrics.discounting import calculate_mission_3_metrics
from findna.features.psychometrics.panic_selling import calculate_mission_2_metrics
from findna.features.psychometrics.prospect_theory import calculate_mission_1_metrics
from findna.platform.logging import get_logger

logger = get_logger(__name__)


class AnalyzerAgent:
    """Analyzer Agent executing pure mathematical models for Missions 1-4."""

    def __init__(self) -> None:
        self.name = "AnalyzerAgent"

    async def execute(self, context: AgentPipelineContext) -> AgentPipelineContext:
        """Runs psychometric calculations using cleaned telemetry."""
        logger.info(
            f"AnalyzerAgent analyzing session {context.session_id}",
            extra={"operation": "analyzer_agent_start", "session_id": context.session_id},
        )

        sub = context.submission
        cleaned = context.cleaned_telemetry

        # 1. Mission 1: Prospect Theory
        m1 = calculate_mission_1_metrics(
            round_1_choice=sub.mission_1.round_1_choice,
            round_2_choice=sub.mission_1.round_2_choice,
            round_3_accepted_ratios=sub.mission_1.round_3_accepted_ratios,
            total_latency_ms=sub.mission_1.total_latency_ms,
            hover_switches=cleaned.total_hover_switches,
        )

        # 2. Mission 2: Panic Selling & Market Crash
        m2 = calculate_mission_2_metrics(
            actions=sub.mission_2.actions,
            final_portfolio_val=sub.mission_2.final_portfolio_val,
            panic_sold_at_pct=sub.mission_2.panic_sold_at_pct,
            total_latency_ms=sub.mission_2.total_latency_ms,
            jitter_clicks=cleaned.total_jitter_clicks,
        )

        # 3. Mission 3: Hyperbolic Discounting & Time Horizon
        m3 = calculate_mission_3_metrics(
            choices=sub.mission_3.choices,
            total_dwell_time_ms=sub.mission_3.total_dwell_time_ms,
        )

        # 4. Mission 4: Budgeting & Financial Discipline
        m4 = calculate_mission_4_metrics(
            allocation=sub.mission_4.allocation,
            shock_handling_strategy=sub.mission_4.shock_handling_strategy,
            remaining_emergency_fund=sub.mission_4.remaining_emergency_fund,
            total_latency_ms=sub.mission_4.total_latency_ms,
        )

        context.m1_result = m1
        context.m2_result = m2
        context.m3_result = m3
        context.m4_result = m4

        context.execution_logs.append(
            f"AnalyzerAgent: M1(Risk={m1.risk_tolerance_score}, λ={m1.loss_aversion_lambda}), "
            f"M2(PSI={m2.panic_selling_index}, ERS={m2.emotional_resilience_score}), "
            f"M3(k={m3.hyperbolic_k}, β={m3.present_bias_beta}), "
            f"M4(FDS={m4.financial_discipline_score}, EPR={m4.emergency_preparedness_ratio})."
        )

        logger.info(
            f"AnalyzerAgent completed for session {context.session_id}",
            extra={"operation": "analyzer_agent_complete", "session_id": context.session_id},
        )
        return context
