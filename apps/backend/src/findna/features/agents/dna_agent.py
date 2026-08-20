"""
Agent 3: Financial DNA Synthesizer Agent.
Synthesizes 6-axis Radar scores, maps Archetypes, and constructs FinancialDNAResult.
"""

from datetime import UTC, datetime

from findna.features.agents.base import AgentPipelineContext, LLMClient
from findna.features.psychometrics.scoring_engine import synthesize_psychometric_profile
from findna.platform.logging import get_logger
from findna.schemas.dna import FinancialDNAResult

logger = get_logger(__name__)


class DNAAgent:
    """Agent 3 responsible for Financial DNA radar synthesis and archetype narrative generation."""

    def __init__(self, llm_client: LLMClient) -> None:
        self.name = "DNAAgent"
        self.llm_client = llm_client

    async def execute(self, context: AgentPipelineContext) -> AgentPipelineContext:
        """Synthesizes radar scores, determines archetype, and builds FinancialDNAResult."""
        logger.info(
            f"DNAAgent synthesizing DNA for session {context.session_id}",
            extra={"operation": "dna_agent_start", "session_id": context.session_id},
        )

        if not (
            context.m1_result and context.m2_result and context.m3_result and context.m4_result
        ):
            msg = "Analyzer results missing in pipeline context."
            raise ValueError(msg)

        panic_sold = context.submission.mission_2.panic_sold_at_pct is not None
        synth = synthesize_psychometric_profile(
            m1=context.m1_result,
            m2=context.m2_result,
            m3=context.m3_result,
            m4=context.m4_result,
            m4_allocation=context.submission.mission_4.allocation,
            hover_switches=context.cleaned_telemetry.total_hover_switches,
            jitter_clicks=context.cleaned_telemetry.total_jitter_clicks,
            panic_sold=panic_sold,
        )

        context.synthesis_result = synth

        dna_result = FinancialDNAResult(
            session_id=context.session_id,
            user_id=context.user_id,
            archetype=synth.archetype,
            archetype_tagline=synth.archetype_tagline,
            archetype_badge_url=synth.archetype_badge_url,
            radar_scores=synth.radar_scores,
            dna_summary=synth.dna_summary,
            key_strengths=synth.key_strengths,
            potential_blindspots=synth.potential_blindspots,
            suitability_risk_tier=synth.suitability_risk_tier,
            created_at=datetime.now(UTC),
        )

        context.dna_result = dna_result
        context.execution_logs.append(
            f"DNAAgent: Classified as '{synth.archetype.value}' with Risk Tier '{synth.suitability_risk_tier.value}'. Biases={len(synth.radar_scores.cognitive_biases)}."
        )

        logger.info(
            f"DNAAgent completed synthesis for session {context.session_id}: Archetype={synth.archetype.value}",
            extra={
                "operation": "dna_agent_complete",
                "session_id": context.session_id,
                "archetype": synth.archetype.value,
                "risk_tier": synth.suitability_risk_tier.value,
            },
        )
        return context
