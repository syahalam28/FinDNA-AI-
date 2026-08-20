"""
Base abstractions, context models, and LLM Client Protocol for the 5-Agent Multi-Agent AI Core.
"""

from collections.abc import AsyncIterator
from dataclasses import dataclass, field
from typing import Protocol

from findna.features.psychometrics.budgeting import Mission4Result
from findna.features.psychometrics.discounting import Mission3Result
from findna.features.psychometrics.panic_selling import Mission2Result
from findna.features.psychometrics.prospect_theory import Mission1Result
from findna.features.psychometrics.scoring_engine import PsychometricSynthesisResult
from findna.platform.config import Settings, get_settings
from findna.platform.logging import get_logger
from findna.schemas.assessment import TelemetryEvent
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.missions import AssessmentSubmissionRequest
from findna.schemas.recommendations import ProductRecommendation

logger = get_logger(__name__)


@dataclass(slots=True)
class CleanedTelemetry:
    """Normalized micro-telemetry metrics aggregated by Observer Agent."""

    total_hover_switches: int = 0
    total_jitter_clicks: int = 0
    average_decision_latency_ms: float = 0.0
    rapid_switch_flag: bool = False
    panic_jitter_flag: bool = False


@dataclass(slots=True)
class AgentPipelineContext:
    """State context passed across the 5-Agent Pipeline."""

    session_id: str
    user_id: str
    submission: AssessmentSubmissionRequest
    raw_telemetry: list[TelemetryEvent] = field(default_factory=list)
    cleaned_telemetry: CleanedTelemetry = field(default_factory=CleanedTelemetry)
    m1_result: Mission1Result | None = None
    m2_result: Mission2Result | None = None
    m3_result: Mission3Result | None = None
    m4_result: Mission4Result | None = None
    synthesis_result: PsychometricSynthesisResult | None = None
    dna_result: FinancialDNAResult | None = None
    recommendations: list[ProductRecommendation] = field(default_factory=list)
    execution_logs: list[str] = field(default_factory=list)


class LLMClient(Protocol):
    """Protocol for LLM interactions supporting generation and streaming."""

    async def generate(self, prompt: str, system_prompt: str | None = None) -> str: ...

    def stream_chat(
        self,
        messages: list[dict[str, str]],
        system_prompt: str | None = None,
    ) -> AsyncIterator[str]: ...


class DeterministicFallbackLLMClient:
    """Reliable deterministic fallback LLM client.

    Guarantees 0 external network dependencies, high speed, and defensible output.
    """

    async def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        prompt_lower = prompt.lower()
        if "dna_summary" in prompt_lower or "archetype" in prompt_lower:
            return (
                "Based on your gamified behavioral telemetry, your profile demonstrates distinct decision-making "
                "patterns under simulated financial risk and time horizons. Your responses have been synthesized into "
                "personalized financial DNA."
            )
        if "recommendation" in prompt_lower:
            return "This product matches your risk appetite and behavioral financial DNA."
        if "brief" in prompt_lower:
            return (
                "Client demonstrates strong composure under market volatility with high preference for structured investments. "
                "Recommended focus on capital preservation combined with systematic dollar-cost averaging."
            )
        return "Insight generated based on your validated Financial DNA profile."

    async def stream_chat(
        self,
        messages: list[dict[str, str]],
        system_prompt: str | None = None,
    ) -> AsyncIterator[str]:
        last_msg = messages[-1]["content"] if messages else "Hello"
        tokens = [
            "Hello! ",
            "I am your ",
            "FinDNA AI Coach. ",
            "Based on your assessed financial behavioral profile, ",
            f"regarding your question on '{last_msg[:40]}...': ",
            "I recommend maintaining a disciplined, diversified strategy aligned with your risk tolerance and goals. ",
            "Would you like to explore structured investments or review your emergency liquidity buffer?",
        ]
        for token in tokens:
            yield token


class GoogleGenAILLMClient:
    """LLM client connecting to Google Gemini API when configured."""

    def __init__(self, api_key: str, model_name: str = "gemini-1.5-pro") -> None:
        self.api_key = api_key
        self.model_name = model_name
        self._fallback = DeterministicFallbackLLMClient()

    async def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        try:
            # Dynamically import google-genai or vertexai if available
            import google.generativeai as genai  # type: ignore

            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=system_prompt,
            )
            response = await model.generate_content_async(prompt)
            return response.text or await self._fallback.generate(prompt, system_prompt)
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                f"Gemini LLM generation failed, falling back to deterministic engine: {exc}",
                extra={"error": str(exc)},
            )
            return await self._fallback.generate(prompt, system_prompt)

    async def stream_chat(
        self,
        messages: list[dict[str, str]],
        system_prompt: str | None = None,
    ) -> AsyncIterator[str]:
        try:
            import google.generativeai as genai  # type: ignore

            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=system_prompt,
            )
            # Format history
            contents = [
                {"role": "user" if m["role"] == "user" else "model", "parts": [m["content"]]}
                for m in messages
            ]
            response = await model.generate_content_async(contents, stream=True)
            async for chunk in response:
                if chunk.text:
                    yield chunk.text
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                f"Gemini LLM streaming failed, falling back to deterministic stream: {exc}",
                extra={"error": str(exc)},
            )
            async for token in self._fallback.stream_chat(messages, system_prompt):
                yield token


def get_llm_client(settings: Settings | None = None) -> LLMClient:
    """Factory function providing configured LLM client."""
    if settings is None:
        settings = get_settings()

    api_key = getattr(settings, "gemini_api_key", None) or getattr(settings, "llm_api_key", None)
    if api_key and api_key.strip():
        model_name = getattr(settings, "llm_model", "gemini-1.5-pro")
        return GoogleGenAILLMClient(api_key=api_key.strip(), model_name=model_name)
    return DeterministicFallbackLLMClient()
