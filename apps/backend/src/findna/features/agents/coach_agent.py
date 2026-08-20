"""
Agent 5: Conversational AI Financial Coach.
Supports SSE streaming tokens, context-aware behavioral nudges, and interactive prompt suggestions.
"""

import json
from collections.abc import AsyncIterator

from findna.features.agents.base import LLMClient
from findna.platform.logging import get_logger
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation

logger = get_logger(__name__)


class CoachAgent:
    """Agent 5 providing context-anchored financial coaching and SSE streaming responses."""

    def __init__(self, llm_client: LLMClient) -> None:
        self.name = "CoachAgent"
        self.llm_client = llm_client

    def build_system_prompt(
        self,
        dna: FinancialDNAResult | None,
        recommendations: list[ProductRecommendation] | None = None,
    ) -> str:
        """Constructs persona system prompt conditioned on the user's financial DNA."""
        if not dna:
            return (
                "You are FinDNA AI Coach, an empathetic, certified financial guide for CIMB Malaysia. "
                "Provide actionable, compliant financial wisdom."
            )

        radar = dna.radar_scores
        biases_str = (
            ", ".join(b.value for b in radar.cognitive_biases)
            if radar.cognitive_biases
            else "None detected"
        )
        products_str = (
            ", ".join(f"{p.product_name} ({p.category.value})" for p in recommendations)
            if recommendations
            else "CIMB Wealth Solutions"
        )

        return (
            f"You are FinDNA AI Coach, an elite behavioral financial advisor powered by CIMB Bank.\n"
            f"Client Profile:\n"
            f"- Archetype: {dna.archetype.value} ('{dna.archetype_tagline}')\n"
            f"- Suitability Risk Tier: {dna.suitability_risk_tier.value}\n"
            f"- Radar Scores: Risk Appetite={radar.risk_appetite:.0f}/100, Loss Aversion={radar.loss_aversion:.0f}/100, "
            f"Time Horizon={radar.time_horizon:.0f}/100, Emotional Resilience={radar.emotional_resilience:.0f}/100, "
            f"Financial Discipline={radar.financial_discipline:.0f}/100, Market Confidence={radar.market_confidence:.0f}/100.\n"
            f"- Cognitive Biases: {biases_str}.\n"
            f"- Matched Products: {products_str}.\n\n"
            f"Guidance Rules:\n"
            f"1. Acknowledge and reinforce their behavioral strengths while gently nudging around blindspots.\n"
            f"2. Reference CIMB solutions and BNM suitability standards naturally.\n"
            f"3. Keep tone encouraging, professional, and clear."
        )

    def generate_suggestions(self, dna: FinancialDNAResult | None) -> list[str]:
        """Provides relevant contextual follow-up prompt chips."""
        if not dna:
            return [
                "What is my Financial DNA archetype?",
                "How can I improve my emergency savings buffer?",
                "Which CIMB investments suit my risk profile?",
            ]

        archetype = dna.archetype.value
        suggestions = [
            f"How does being '{archetype}' affect my investment choices?",
            "How can I set up automated dollar-cost averaging in CIMB OCTO?",
            "What should I do during a sudden stock market correction?",
        ]
        if dna.radar_scores.time_horizon >= 70.0:
            suggestions.append("How can PRS tax relief boost my long-term compounding?")
        else:
            suggestions.append("What micro-saving strategies can help build my safety net?")
        return suggestions[:3]

    async def stream_coach_chat(
        self,
        session_id: str,
        user_message: str,
        dna: FinancialDNAResult | None = None,
        recommendations: list[ProductRecommendation] | None = None,
        history: list[dict[str, str]] | None = None,
    ) -> AsyncIterator[str]:
        """Async generator yielding Server-Sent Events (SSE) formatted text chunks."""
        logger.info(
            f"CoachAgent streaming chat for session {session_id}",
            extra={"operation": "coach_stream_start", "session_id": session_id},
        )

        # 1. Yield Start Event
        start_payload = {
            "session_id": session_id,
            "archetype": dna.archetype.value if dna else "General",
        }
        yield f"event: start\ndata: {json.dumps(start_payload)}\n\n"

        # 2. Build conversation context
        system_prompt = self.build_system_prompt(dna, recommendations)
        messages: list[dict[str, str]] = []
        if history:
            messages.extend(history)
        messages.append({"role": "user", "content": user_message})

        # 3. Stream Token Chunks
        try:
            async for token in self.llm_client.stream_chat(messages, system_prompt=system_prompt):
                chunk_payload = {"token": token}
                yield f"event: token\ndata: {json.dumps(chunk_payload)}\n\n"
        except Exception as exc:  # noqa: BLE001
            logger.error(f"Coach streaming error: {exc}", extra={"error": str(exc)})
            err_payload = {"error": "Coach streaming interrupted. Resuming with cached advice."}
            yield f"event: error\ndata: {json.dumps(err_payload)}\n\n"

        # 4. Yield Contextual Suggestions Event
        suggestions = self.generate_suggestions(dna)
        yield f"event: suggestion\ndata: {json.dumps({'suggestions': suggestions})}\n\n"

        # 5. Yield Done Event
        yield f"event: done\ndata: {json.dumps({'status': 'completed'})}\n\n"

        logger.info(
            f"CoachAgent streaming completed for session {session_id}",
            extra={"operation": "coach_stream_complete", "session_id": session_id},
        )
