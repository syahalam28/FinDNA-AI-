"""
Pure mathematical functions for Prospect Theory & Loss Aversion scoring (Mission 1).
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Mission1Result:
    """Calculated metrics for Mission 1 (Treasure Choice)."""

    risk_tolerance_score: float  # 0.0 - 100.0
    loss_aversion_lambda: float  # typically 1.0 - 4.0
    hesitation_index: float  # 0.0 - 100.0
    loss_aversion_score: float  # 0.0 - 100.0


def calculate_mission_1_metrics(
    round_1_choice: str,
    round_2_choice: str,
    round_3_accepted_ratios: list[float],
    total_latency_ms: int,
    hover_switches: int = 0,
) -> Mission1Result:
    """Calculates risk tolerance and loss aversion parameter lambda from Mission 1.

    Args:
        round_1_choice: 'option_a_guaranteed' or 'option_b_gamble'
        round_2_choice: 'option_a_guaranteed_loss' or 'option_b_gamble_loss'
        round_3_accepted_ratios: Multipliers where user accepted mixed gambles (e.g. [1.25, 2.0])
        total_latency_ms: Decision duration in ms
        hover_switches: Number of option toggles before final choice

    Returns:
        Mission1Result with normalized scores.
    """
    # 1. Base Risk Tolerance Score (0 to 100)
    risk_score = 50.0
    if round_1_choice == "option_b_gamble":
        risk_score += 25.0
    else:
        risk_score -= 20.0

    # Gambles in loss domain reflect risk-seeking for losses (Prospect Theory Reflection Effect)
    if round_2_choice == "option_b_gamble_loss":
        risk_score += 10.0
    else:
        risk_score -= 5.0

    # 2. Loss Aversion Lambda (λ) Estimation
    # λ = Gain / Loss threshold. Standard benchmark ~ 2.25
    if not round_3_accepted_ratios:
        loss_lambda = 3.5  # Refused all gambles: high loss aversion
        risk_score -= 15.0
    else:
        lowest_accepted_ratio = min(round_3_accepted_ratios)
        # Lower ratio accepted -> lower loss aversion (more willing to accept risk of loss)
        loss_lambda = max(1.0, min(4.0, 4.0 - lowest_accepted_ratio))
        if lowest_accepted_ratio <= 1.5:
            risk_score += 15.0
        elif lowest_accepted_ratio <= 2.25:
            risk_score += 5.0

    # 3. Hesitation Index
    latency_penalty = min(50.0, total_latency_ms / 500.0)
    switch_penalty = min(50.0, hover_switches * 10.0)
    hesitation = min(100.0, latency_penalty + switch_penalty)

    # Loss Aversion on a normalized 0-100 scale
    loss_aversion_score = min(100.0, max(0.0, (loss_lambda - 1.0) / 3.0 * 100.0))

    # Final Risk Tolerance normalization [0, 100]
    normalized_risk = max(0.0, min(100.0, risk_score + (10.0 if loss_lambda < 2.0 else -10.0)))

    return Mission1Result(
        risk_tolerance_score=round(normalized_risk, 2),
        loss_aversion_lambda=round(loss_lambda, 2),
        hesitation_index=round(hesitation, 2),
        loss_aversion_score=round(loss_aversion_score, 2),
    )
