"""
Pure Business Logic for Relationship Manager (RM) Brief Pack Generation & Psychometric Drift.
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from findna.schemas.base import ArchetypeEnum, RiskLevelEnum
from findna.schemas.dna import FinancialDNAResult
from findna.schemas.rm import PsychometricDriftSummary


def generate_talking_points(dna: FinancialDNAResult) -> list[str]:
    """Generates tailored client conversation starters based on Financial DNA."""
    archetype = dna.archetype
    radar = dna.radar_scores

    points: list[str] = [
        f"Acknowledge client's '{archetype.value}' behavioral profile and praise their financial discipline ({radar.financial_discipline:.0f}/100).",
    ]

    if archetype == ArchetypeEnum.CALCULATED_STRATEGIST:
        points.append(
            "Discuss strategic asset allocation and long-term equity growth potential in Asian tech megatrends."
        )
        points.append(
            "Present quantitative backtests and risk-adjusted Sharpe ratios for recommended Unit Trust funds."
        )
    elif archetype == ArchetypeEnum.CAUTIOUS_PRESERVER:
        points.append(
            "Emphasize PIDM insurance protection and Shariah capital-preservation features."
        )
        points.append(
            "Demonstrate how high-yield Islamic Sukuk funds generate defensive yield without excessive equity drawdown."
        )
    elif archetype == ArchetypeEnum.DYNAMIC_VISIONARY:
        points.append(
            "Introduce high-conviction growth themes and international equity diversification."
        )
        points.append("Discuss structured notes and asymmetric market upside participation.")
    elif archetype == ArchetypeEnum.DISCIPLINED_BUILDER:
        points.append(
            "Highlight tax relief optimization up to RM3,000 via Principal Islamic PRS Plus."
        )
        points.append("Review compounding trajectory over 5 to 10 year investment horizons.")
    elif archetype == ArchetypeEnum.IMPULSIVE_OPPORTUNIST:
        points.append(
            "Suggest automated micro-saving rules (CIMB Goal Save-i) to lock in gains seamlessly."
        )
        points.append(
            "Position systematic DCA to remove timing stress and curb impulsive market re-entries."
        )
    else:  # Balanced Explorer
        points.append(
            "Explore core-satellite wealth strategy combining defensive sukuk with selective growth funds."
        )
        points.append("Review liquidity needs for short-term vs mid-term financial goals.")

    return points


def generate_psychological_framing_advice(dna: FinancialDNAResult) -> str:
    """Generates framing advice for the RM based on the client's biases and archetype."""
    archetype = dna.archetype

    if archetype == ArchetypeEnum.CALCULATED_STRATEGIST:
        return "Focus on alpha generation, macroeconomic tailwinds, and asymmetric risk-reward structures. Avoid overly defensive pitches as they may trigger disinterest."
    if archetype == ArchetypeEnum.CAUTIOUS_PRESERVER:
        return "Lead with capital preservation, downside risk bounds, and Shariah liquidity. Reassure that principal security is paramount before showing returns."
    if archetype == ArchetypeEnum.DYNAMIC_VISIONARY:
        return "Highlight multi-year compounding and global innovation themes. Channel excitement into structured, diversified vehicles rather than single speculative bets."
    if archetype == ArchetypeEnum.DISCIPLINED_BUILDER:
        return "Frame solutions around systematic contribution plans, goal milestones, and retirement tax efficiency (PRS)."
    if archetype == ArchetypeEnum.IMPULSIVE_OPPORTUNIST:
        return "Emphasize automated guardrails, systematic DCA, and friction on withdrawals to counteract impulse decisions."
    return "Adopt a balanced multi-asset perspective, highlighting steady yield combined with selective equity upside."


def compute_psychometric_drift(
    current_dna: FinancialDNAResult,
    previous_dna: FinancialDNAResult | None,
) -> PsychometricDriftSummary | None:
    """Detects behavioral drift between current and prior assessment sessions."""
    if not previous_dna:
        return None

    curr_radar = current_dna.radar_scores
    prev_radar = previous_dna.radar_scores

    risk_delta = round(curr_radar.risk_appetite - prev_radar.risk_appetite, 1)
    loss_delta = round(curr_radar.loss_aversion - prev_radar.loss_aversion, 1)

    drift_detected = (
        abs(risk_delta) >= 15.0
        or abs(loss_delta) >= 15.0
        or current_dna.archetype != previous_dna.archetype
    )

    severity = "NONE"
    if drift_detected:
        if abs(risk_delta) >= 25.0 or abs(loss_delta) >= 25.0:
            severity = "HIGH"
        else:
            severity = "MODERATE"

    return PsychometricDriftSummary(
        drift_detected=drift_detected,
        risk_appetite_delta=risk_delta,
        loss_aversion_delta=loss_delta,
        previous_archetype=previous_dna.archetype,
        current_archetype=current_dna.archetype,
        drift_severity=severity,
    )


def generate_compliance_notes_str(dna: FinancialDNAResult) -> str:
    """Generates BNM regulatory compliance verification notes for RM records."""
    tier = dna.suitability_risk_tier
    if tier == RiskLevelEnum.CONSERVATIVE:
        return f"Verified BNM Risk Suitability Classification: {tier.value}. Strict restriction: Aggressive/Complex structured notes require explicit opt-in and enhanced RM suitability disclosure."
    return f"Verified BNM Risk Suitability Classification: {tier.value}. Product recommendations conform to verified risk tolerance score and investment time horizon."
