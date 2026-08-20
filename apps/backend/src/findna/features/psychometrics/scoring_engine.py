"""
Psychometric Synthesis & Radar Scoring Engine.
Synthesizes 4-mission gamified results into 6-axis Radar and maps Archetypes.
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from dataclasses import dataclass
from typing import Any

from findna.features.psychometrics.budgeting import Mission4Result
from findna.features.psychometrics.discounting import Mission3Result
from findna.features.psychometrics.panic_selling import Mission2Result
from findna.features.psychometrics.prospect_theory import Mission1Result
from findna.schemas.base import ArchetypeEnum, CognitiveBiasEnum, RiskLevelEnum
from findna.schemas.dna import PsychometricScores


@dataclass(frozen=True, slots=True)
class PsychometricSynthesisResult:
    """Full synthesis result produced by psychometric engine."""

    radar_scores: PsychometricScores
    archetype: ArchetypeEnum
    archetype_tagline: str
    archetype_badge_url: str
    suitability_risk_tier: RiskLevelEnum
    dna_summary: str
    key_strengths: list[str]
    potential_blindspots: list[str]


# Target Archetype Centroids across 6 axes:
# [Risk Appetite, Loss Aversion, Time Horizon, Emotional Resilience, Financial Discipline, Market Confidence]
ARCHETYPE_PROFILES: dict[ArchetypeEnum, dict[str, Any]] = {
    ArchetypeEnum.CALCULATED_STRATEGIST: {
        "centroid": (80.0, 30.0, 85.0, 85.0, 80.0, 75.0),
        "tagline": "Disciplined risk-taker navigating volatility with data-backed composure.",
        "badge_url": "/badges/calculated-strategist.svg",
        "default_risk_tier": RiskLevelEnum.GROWTH,
        "summary": "You make highly analytical, calculated decisions under market stress. You understand risk-adjusted returns and avoid panic reactions during market turbulence.",
        "strengths": [
            "High composure during market drawdowns",
            "Strong long-term compound horizon orientation",
            "Analytical risk-reward trade-off calibration",
        ],
        "blindspots": [
            "May over-analyze and suffer from analysis paralysis in rapid markets",
            "Tendency to underestimate black-swan liquidity needs",
        ],
    },
    ArchetypeEnum.CAUTIOUS_PRESERVER: {
        "centroid": (25.0, 85.0, 45.0, 40.0, 85.0, 30.0),
        "tagline": "Safety-first steward prioritizing capital preservation and liquidity buffers.",
        "badge_url": "/badges/cautious-preserver.svg",
        "default_risk_tier": RiskLevelEnum.CONSERVATIVE,
        "summary": "You prioritize peace of mind and capital preservation above aggressive growth. You maintain robust emergency buffers and prefer capital-protected instruments.",
        "strengths": [
            "Excellent emergency liquidity and debt avoidance",
            "High budgeting structure and savings consistency",
            "Protection against market crash drawdowns",
        ],
        "blindspots": [
            "Inflation erosion risk from excessive cash allocations",
            "High sensitivity to paper losses leading to missed growth opportunities",
        ],
    },
    ArchetypeEnum.DYNAMIC_VISIONARY: {
        "centroid": (90.0, 25.0, 75.0, 75.0, 50.0, 90.0),
        "tagline": "Opportunistic trailblazer thriving on asymmetric upside and market dislocation.",
        "badge_url": "/badges/dynamic-visionary.svg",
        "default_risk_tier": RiskLevelEnum.AGGRESSIVE,
        "summary": "You aggressively seize high-growth opportunities and view market crashes as prime buying moments. You have a high appetite for innovative wealth creation.",
        "strengths": [
            "Fearless dip buying during severe market corrections",
            "High conviction in growth and disruptive sectors",
            "Low friction to exploring new asset classes",
        ],
        "blindspots": [
            "Susceptible to portfolio concentration risk",
            "May neglect defensive cash buffers and emergency reserves",
        ],
    },
    ArchetypeEnum.DISCIPLINED_BUILDER: {
        "centroid": (55.0, 45.0, 90.0, 70.0, 90.0, 60.0),
        "tagline": "Methodical wealth architect compounding steady gains through structured discipline.",
        "badge_url": "/badges/disciplined-builder.svg",
        "default_risk_tier": RiskLevelEnum.BALANCED,
        "summary": "You excel at systematic saving, patient compound horizons, and structured budget allocations. You build sustainable long-term wealth through consistency.",
        "strengths": [
            "Outstanding budget adherence and wealth-building rate",
            "Unwavering patience for multi-year compounding rewards",
            "Pragmatic, disciplined asset allocation",
        ],
        "blindspots": [
            "Reluctance to dynamically seize rapid tactical market opportunities",
            "Over-rigid budgeting that may resist flexible opportunistic spending",
        ],
    },
    ArchetypeEnum.IMPULSIVE_OPPORTUNIST: {
        "centroid": (70.0, 50.0, 30.0, 45.0, 35.0, 70.0),
        "tagline": "Agile action-taker prone to FOMO and short-term reward pursuit.",
        "badge_url": "/badges/impulsive-opportunist.svg",
        "default_risk_tier": RiskLevelEnum.MODERATE,
        "summary": "You are energetic and quick to react to opportunities, but have a tendency toward present bias and rapid tactical shifts influenced by short-term excitement.",
        "strengths": [
            "Quick decision-making and high market responsiveness",
            "Willingness to take actionable calculated bets",
            "High adaptability to emerging market trends",
        ],
        "blindspots": [
            "Vulnerability to FOMO and panic-rebalancing during volatility",
            "Impatience with multi-year compound lockups and higher discretionary spend",
        ],
    },
    ArchetypeEnum.BALANCED_EXPLORER: {
        "centroid": (55.0, 50.0, 55.0, 55.0, 60.0, 55.0),
        "tagline": "Pragmatic generalist maintaining equilibrium between growth and security.",
        "badge_url": "/badges/balanced-explorer.svg",
        "default_risk_tier": RiskLevelEnum.BALANCED,
        "summary": "You exhibit a healthy balance between wealth accumulation and safety. You are receptive to diversified investment options while maintaining sensible safety nets.",
        "strengths": [
            "Well-rounded financial perspective with adaptable risk appetite",
            "Moderate composure under typical market conditions",
            "Sensible split between savings, needs, and wealth building",
        ],
        "blindspots": [
            "May lack conviction during extreme market cycle extremes",
            "Could benefit from more proactive tax and compound optimization",
        ],
    },
}


def synthesize_psychometric_profile(
    m1: Mission1Result,
    m2: Mission2Result,
    m3: Mission3Result,
    m4: Mission4Result,
    m4_allocation: Any = None,
    hover_switches: int = 0,
    jitter_clicks: int = 0,
    panic_sold: bool = False,
) -> PsychometricSynthesisResult:
    """Synthesizes mission metrics into 6-axis radar scores and assigns archetype & biases."""
    # 1. Compute 6-Axis Radar Scores (0.0 to 100.0)
    risk_appetite = round(
        max(
            0.0,
            min(
                100.0,
                m1.risk_tolerance_score * 0.55
                + m2.market_confidence_score * 0.25
                + m3.time_horizon_score * 0.20,
            ),
        ),
        2,
    )

    loss_aversion = round(
        max(0.0, min(100.0, m1.loss_aversion_score * 0.75 + m2.panic_selling_index * 0.25)),
        2,
    )

    time_horizon = round(
        max(
            0.0, min(100.0, m3.time_horizon_score * 0.75 + (m4.wealth_building_rate / 40.0 * 25.0))
        ),
        2,
    )

    emotional_resilience = round(
        max(
            0.0,
            min(100.0, m2.emotional_resilience_score * 0.85 + (100.0 - m1.hesitation_index) * 0.15),
        ),
        2,
    )

    financial_discipline = round(
        max(
            0.0,
            min(
                100.0, m4.financial_discipline_score * 0.75 + m4.emergency_preparedness_ratio * 0.25
            ),
        ),
        2,
    )

    market_confidence = round(
        max(0.0, min(100.0, m2.market_confidence_score * 0.70 + m1.risk_tolerance_score * 0.30)),
        2,
    )

    # 2. Detect Cognitive Biases
    biases: list[CognitiveBiasEnum] = []

    if loss_aversion >= 65.0 or m1.loss_aversion_lambda >= 2.5:
        biases.append(CognitiveBiasEnum.LOSS_AVERSION)

    if time_horizon <= 45.0 or m3.present_bias_beta <= 0.82:
        biases.append(CognitiveBiasEnum.PRESENT_BIAS)

    if hover_switches >= 3 or (m3.time_horizon_score <= 50.0 and risk_appetite >= 60.0):
        biases.append(CognitiveBiasEnum.FOMO_SUSCEPTIBLE)

    if emotional_resilience <= 45.0 or m2.panic_selling_index >= 55.0 or panic_sold:
        biases.append(CognitiveBiasEnum.PANIC_PRONE)

    if risk_appetite <= 35.0 and loss_aversion >= 65.0:
        biases.append(CognitiveBiasEnum.OVER_CONSERVATIVE)

    # Check cash hoarder
    savings_pct = (
        float(
            getattr(m4_allocation, "savings_pct", 0.0)
            or (m4_allocation.get("savings_pct", 0.0) if isinstance(m4_allocation, dict) else 0.0)
        )
        if m4_allocation
        else 0.0
    )
    investments_pct = (
        float(
            getattr(m4_allocation, "investments_pct", 0.0)
            or (
                m4_allocation.get("investments_pct", 0.0)
                if isinstance(m4_allocation, dict)
                else 0.0
            )
        )
        if m4_allocation
        else 0.0
    )
    if savings_pct >= 35.0 and investments_pct <= 5.0 and risk_appetite <= 45.0:
        biases.append(CognitiveBiasEnum.CASH_HOARDER)

    if jitter_clicks >= 3 and (panic_sold or m2.jitter_penalty >= 15.0):
        biases.append(CognitiveBiasEnum.HERD_MENTALITY)

    if m3.hyperbolic_k >= 0.15:
        biases.append(CognitiveBiasEnum.HYPERBOLIC_DISCOUNTER)

    radar = PsychometricScores(
        risk_appetite=risk_appetite,
        loss_aversion=loss_aversion,
        time_horizon=time_horizon,
        emotional_resilience=emotional_resilience,
        financial_discipline=financial_discipline,
        market_confidence=market_confidence,
        cognitive_biases=biases,
    )

    # 3. Archetype Centroid Distance Matching
    current_vector = (
        risk_appetite,
        loss_aversion,
        time_horizon,
        emotional_resilience,
        financial_discipline,
        market_confidence,
    )

    best_archetype = ArchetypeEnum.BALANCED_EXPLORER
    min_distance = float("inf")

    for archetype, profile in ARCHETYPE_PROFILES.items():
        centroid = profile["centroid"]
        dist = sum((a - b) ** 2 for a, b in zip(current_vector, centroid, strict=True)) ** 0.5
        if dist < min_distance:
            min_distance = dist
            best_archetype = archetype

    profile_data = ARCHETYPE_PROFILES[best_archetype]

    # 4. Suitability Risk Tier Calculation (BNM Alignment)
    if risk_appetite < 30.0:
        risk_tier = RiskLevelEnum.CONSERVATIVE
    elif risk_appetite < 50.0:
        risk_tier = RiskLevelEnum.MODERATE
    elif risk_appetite < 70.0:
        risk_tier = RiskLevelEnum.BALANCED
    elif risk_appetite < 85.0:
        risk_tier = RiskLevelEnum.GROWTH
    else:
        risk_tier = RiskLevelEnum.AGGRESSIVE

    return PsychometricSynthesisResult(
        radar_scores=radar,
        archetype=best_archetype,
        archetype_tagline=profile_data["tagline"],
        archetype_badge_url=profile_data["badge_url"],
        suitability_risk_tier=risk_tier,
        dna_summary=profile_data["summary"],
        key_strengths=list(profile_data["strengths"]),
        potential_blindspots=list(profile_data["blindspots"]),
    )
