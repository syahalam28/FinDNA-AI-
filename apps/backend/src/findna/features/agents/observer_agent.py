"""
Agent 1: Observer Agent.
Aggregates micro-telemetry, normalizes latencies, and cleans the event stream.
"""

from findna.features.agents.base import AgentPipelineContext, CleanedTelemetry
from findna.platform.logging import get_logger

logger = get_logger(__name__)


class ObserverAgent:
    """Observer Agent processing raw UI events and mission timings into normalized signals."""

    def __init__(self) -> None:
        self.name = "ObserverAgent"

    async def execute(self, context: AgentPipelineContext) -> AgentPipelineContext:
        """Cleans and aggregates telemetry events."""
        logger.info(
            f"ObserverAgent processing telemetry for session {context.session_id}",
            extra={"operation": "observer_agent_start", "session_id": context.session_id},
        )

        sub = context.submission
        raw_events = context.raw_telemetry

        # 1. Aggregate from submission objects
        hover_switches = sub.mission_1.hover_switches
        jitter_clicks = sub.mission_2.jitter_clicks

        # 2. Extract from raw telemetry stream if present
        for event in raw_events:
            if event.event_type == "hover_switch":
                hover_switches += 1
            elif event.event_type in {"jitter_click", "panic_trigger"}:
                jitter_clicks += 1

        # 3. Compute aggregate latencies
        total_latencies = [
            sub.mission_1.total_latency_ms,
            sub.mission_2.total_latency_ms,
            sub.mission_3.total_dwell_time_ms,
            sub.mission_4.total_latency_ms,
        ]
        avg_latency = sum(total_latencies) / max(1, len(total_latencies))

        cleaned = CleanedTelemetry(
            total_hover_switches=hover_switches,
            total_jitter_clicks=jitter_clicks,
            average_decision_latency_ms=round(avg_latency, 2),
            rapid_switch_flag=hover_switches >= 3,
            panic_jitter_flag=jitter_clicks >= 3,
        )

        context.cleaned_telemetry = cleaned
        context.execution_logs.append(
            f"ObserverAgent: Normalized {len(raw_events)} events. Switches={hover_switches}, Jitters={jitter_clicks}, AvgLatency={avg_latency:.1f}ms."
        )

        logger.info(
            f"ObserverAgent completed for session {context.session_id}",
            extra={"operation": "observer_agent_complete", "session_id": context.session_id},
        )
        return context
