"""
Multi-Agent Pipeline Orchestrator.
Sequentially coordinates Observer -> Analyzer -> DNA Synthesizer -> Recommendation Agents.
"""

import time

from findna.features.agents.analyzer_agent import AnalyzerAgent
from findna.features.agents.base import (
    AgentPipelineContext,
    LLMClient,
    get_llm_client,
)
from findna.features.agents.coach_agent import CoachAgent
from findna.features.agents.dna_agent import DNAAgent
from findna.features.agents.observer_agent import ObserverAgent
from findna.features.agents.recommendation_agent import RecommendationAgent
from findna.platform.config import Settings
from findna.platform.logging import get_logger
from findna.schemas.assessment import TelemetryEvent
from findna.schemas.missions import AssessmentSubmissionRequest

logger = get_logger(__name__)


class FinancialDNAPipeline:
    """5-Agent Multi-Agent Pipeline coordinating behavioral analysis, DNA synthesis, and product matchmaking."""

    def __init__(
        self,
        llm_client: LLMClient | None = None,
        settings: Settings | None = None,
    ) -> None:
        self.llm_client = llm_client or get_llm_client(settings)
        self.observer = ObserverAgent()
        self.analyzer = AnalyzerAgent()
        self.dna_synthesizer = DNAAgent(llm_client=self.llm_client)
        self.recommendation_engine = RecommendationAgent(llm_client=self.llm_client)
        self.coach = CoachAgent(llm_client=self.llm_client)

    async def execute_pipeline(
        self,
        submission: AssessmentSubmissionRequest,
        raw_telemetry: list[TelemetryEvent] | None = None,
    ) -> AgentPipelineContext:
        """Executes the multi-agent graph from raw submission to synthesized DNA and recommendations."""
        start_time = time.perf_counter()
        session_id = submission.session_id
        user_id = submission.user_id

        logger.info(
            f"Executing Financial DNA Multi-Agent Pipeline for session {session_id}",
            extra={"operation": "pipeline_start", "session_id": session_id, "user_id": user_id},
        )

        context = AgentPipelineContext(
            session_id=session_id,
            user_id=user_id,
            submission=submission,
            raw_telemetry=raw_telemetry or [],
        )

        try:
            # Step 1: Observer Agent
            context = await self.observer.execute(context)

            # Step 2: Analyzer Agent
            context = await self.analyzer.execute(context)

            # Step 3: DNA Synthesizer Agent
            context = await self.dna_synthesizer.execute(context)

            # Step 4: Recommendation Agent
            context = await self.recommendation_engine.execute(context)

            duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
            logger.info(
                f"Multi-Agent Pipeline completed successfully for session {session_id} in {duration_ms}ms",
                extra={
                    "operation": "pipeline_complete",
                    "session_id": session_id,
                    "duration_ms": duration_ms,
                    "archetype": context.dna_result.archetype.value
                    if context.dna_result
                    else "unknown",
                },
            )
            return context

        except Exception as exc:
            duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
            logger.error(
                f"Multi-Agent Pipeline failed for session {session_id}: {exc}",
                extra={
                    "operation": "pipeline_failed",
                    "session_id": session_id,
                    "duration_ms": duration_ms,
                    "error": str(exc),
                },
            )
            raise
