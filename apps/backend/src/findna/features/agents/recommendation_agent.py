"""
Agent 4: Recommendation Agent.
Matches CIMB Wealth products against Financial DNA profile and verifies BNM suitability.
"""

from findna.features.agents.base import AgentPipelineContext, LLMClient
from findna.features.recommendations.catalog import (
    CIMB_PRODUCT_CATALOG,
    CIMBProductDef,
)
from findna.platform.logging import get_logger
from findna.schemas.base import CognitiveBiasEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.recommendations import ProductRecommendation

logger = get_logger(__name__)


class RecommendationAgent:
    """Agent 4 responsible for product matchmaking and regulatory suitability verification."""

    def __init__(self, llm_client: LLMClient) -> None:
        self.name = "RecommendationAgent"
        self.llm_client = llm_client

    def _compute_product_fit(
        self,
        product: CIMBProductDef,
        dna: FinancialDNAResult,
    ) -> tuple[float, bool, str]:
        """Calculates match score (0-100), suitability flag, and rationale."""
        score = 40.0
        radar = dna.radar_scores

        # 1. Archetype direct match
        if dna.archetype in product.target_archetypes:
            score += 30.0

        # 2. Risk Level alignment
        risk_map = {
            RiskLevelEnum.CONSERVATIVE: 1,
            RiskLevelEnum.MODERATE: 2,
            RiskLevelEnum.BALANCED: 3,
            RiskLevelEnum.GROWTH: 4,
            RiskLevelEnum.AGGRESSIVE: 5,
        }
        user_risk_num = risk_map.get(dna.suitability_risk_tier, 3)
        prod_risk_num = risk_map.get(product.risk_level, 3)
        risk_diff = abs(user_risk_num - prod_risk_num)

        if risk_diff == 0:
            score += 20.0
        elif risk_diff == 1:
            score += 10.0
        elif risk_diff >= 3:
            score -= 25.0

        # 3. Psychometric axis synergies
        if radar.time_horizon >= 70.0 and product.category.value in {
            "Unit Trusts & Mutual Funds",
            "Retirement & PRS",
        }:
            score += 10.0
        if radar.loss_aversion >= 65.0 and product.category.value in {
            "Savings & Fixed Deposits",
            "Structured Investments",
        }:
            score += 10.0
        if (
            CognitiveBiasEnum.PRESENT_BIAS in radar.cognitive_biases
            and product.category.value == "Goal Savings & Micro-Investing"
        ):
            score += 15.0

        # 4. BNM Regulatory Suitability Checks
        # Unsuitable if user is Conservative and product is Aggressive structured note
        suitability_passed = True
        if user_risk_num < prod_risk_num and risk_diff >= 2:
            suitability_passed = False
            score = max(10.0, score - 30.0)

        match_score = round(max(0.0, min(99.0, score)), 1)

        # 5. Tailored match rationale
        rationale = (
            f"Tailored for your '{dna.archetype.value}' profile. With a risk appetite of {radar.risk_appetite:.0f}/100 "
            f"and time horizon of {radar.time_horizon:.0f}/100, this {product.category.value} solution complements "
            f"your wealth goals while respecting your behavioral boundaries."
        )

        return match_score, suitability_passed, rationale

    async def execute(self, context: AgentPipelineContext) -> AgentPipelineContext:
        """Matches products against DNA profile and populates context recommendations."""
        logger.info(
            f"RecommendationAgent matching products for session {context.session_id}",
            extra={"operation": "recommendation_agent_start", "session_id": context.session_id},
        )

        dna = context.dna_result
        if not dna:
            msg = "Financial DNA result missing in pipeline context."
            raise ValueError(msg)

        scored_products: list[ProductRecommendation] = []

        for prod in CIMB_PRODUCT_CATALOG:
            if not prod.is_active:
                continue

            match_score, suitable, rationale = self._compute_product_fit(prod, dna)

            scored_products.append(
                ProductRecommendation(
                    product_id=prod.id,
                    product_name=prod.name,
                    category=prod.category,
                    match_score=match_score,
                    risk_level=prod.risk_level,
                    expected_return_pct=prod.expected_return_pa,
                    min_investment_myr=prod.min_investment_myr,
                    recommendation_reason=rationale,
                    cimb_product_url=prod.cimb_url,
                    regulatory_suitability_passed=suitable,
                )
            )

        # Sort by match score descending and take top 4
        scored_products.sort(key=lambda p: p.match_score, reverse=True)
        top_recommendations = scored_products[:4]

        context.recommendations = top_recommendations
        context.execution_logs.append(
            f"RecommendationAgent: Selected top {len(top_recommendations)} CIMB products (Top match: {top_recommendations[0].product_name} - {top_recommendations[0].match_score}%)."
        )

        logger.info(
            f"RecommendationAgent completed for session {context.session_id}",
            extra={
                "operation": "recommendation_agent_complete",
                "session_id": context.session_id,
                "top_product": top_recommendations[0].product_name
                if top_recommendations
                else "none",
            },
        )
        return context
