"""
Pure mathematical functions for Hyperbolic Discounting & Time Horizon scoring (Mission 3).
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class Mission3Result:
    """Calculated metrics for Mission 3 (Delayed Reward Challenge)."""

    hyperbolic_k: float  # Fitted discount rate parameter k (>= 0.0)
    present_bias_beta: float  # Quasi-hyperbolic beta parameter (0.0 - 1.0)
    time_horizon_score: float  # 0.0 - 100.0 (higher = patient compounder)
    compound_patience_index: float  # 0.0 - 100.0


def calculate_mission_3_metrics(
    choices: list[Any],
    total_dwell_time_ms: int,
) -> Mission3Result:
    """Calculates hyperbolic discount rate k, present bias beta, and time horizon score.

    Model: V = A / (1 + k * D)
    where:
        V = Present subjective value (present_val)
        A = Nominal delayed payout (future_val)
        D = Delay in months (delay_months)
        k = Discount parameter

    Args:
        choices: Sequence of choice records with delay_months, present_val, future_val, chosen_option ('instant' or 'delayed')
        total_dwell_time_ms: Total time spent evaluating options

    Returns:
        Mission3Result with normalized time horizon metrics.
    """
    delayed_count = 0
    total_choices = max(1, len(choices))
    k_estimates: list[float] = []
    chose_instant_month_1 = False

    for choice in choices:
        delay = getattr(choice, "delay_months", 0) or (
            choice.get("delay_months", 0) if isinstance(choice, dict) else 0
        )
        present_val = getattr(choice, "present_val", 1000.0) or (
            choice.get("present_val", 1000.0) if isinstance(choice, dict) else 1000.0
        )
        future_val = getattr(choice, "future_val", 1000.0) or (
            choice.get("future_val", 1000.0) if isinstance(choice, dict) else 1000.0
        )
        chosen = getattr(choice, "chosen_option", "instant") or (
            choice.get("chosen_option", "instant") if isinstance(choice, dict) else "instant"
        )

        if chosen == "delayed":
            delayed_count += 1
            # User is willing to wait, meaning their personal k is <= (future_val - present_val) / (present_val * delay)
            if delay > 0 and present_val > 0:
                implied_k = max(0.001, (future_val - present_val) / (present_val * delay))
                k_estimates.append(implied_k)
        else:
            if delay == 1:
                chose_instant_month_1 = True
            if delay > 0 and present_val > 0:
                implied_k = max(0.001, (future_val - present_val) / (present_val * delay)) * 1.5
                k_estimates.append(implied_k)

    # 1. Hyperbolic k calculation
    if not k_estimates:
        hyperbolic_k = 0.5  # High impatience default
    elif delayed_count == total_choices:
        # Chose all delayed rewards -> very low discount rate (patient)
        hyperbolic_k = round(min(k_estimates) * 0.5, 4)
    elif delayed_count == 0:
        # Chose all instant rewards -> very high discount rate
        hyperbolic_k = round(max(k_estimates) * 1.5, 4)
    else:
        hyperbolic_k = round(sum(k_estimates) / len(k_estimates), 4)

    # 2. Present Bias Beta (β)
    # β = 1.0 indicates zero present bias (pure exponential/hyperbolic patience)
    # β < 0.8 indicates severe present bias (craves immediate reward)
    if chose_instant_month_1 and delayed_count <= 1:
        present_bias_beta = 0.65
    elif chose_instant_month_1:
        present_bias_beta = 0.80
    elif delayed_count == total_choices:
        present_bias_beta = 0.98
    else:
        present_bias_beta = round(0.70 + (delayed_count / total_choices) * 0.25, 2)

    # 3. Time Horizon Score (0 to 100)
    # Base mapping from delayed ratio
    patience_ratio = delayed_count / total_choices
    raw_time_score = patience_ratio * 80.0 + (present_bias_beta * 20.0)

    # Dwell time bonus for deliberate consideration (vs rushed instant clicking)
    if total_dwell_time_ms >= 10000:
        raw_time_score += 5.0

    time_horizon_score = max(0.0, min(100.0, raw_time_score))
    compound_patience_index = max(
        0.0, min(100.0, time_horizon_score * 0.9 + (1.0 - min(1.0, hyperbolic_k)) * 10.0)
    )

    return Mission3Result(
        hyperbolic_k=round(hyperbolic_k, 4),
        present_bias_beta=round(present_bias_beta, 2),
        time_horizon_score=round(time_horizon_score, 2),
        compound_patience_index=round(compound_patience_index, 2),
    )
