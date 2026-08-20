"""
Pure mathematical functions for Panic Selling & Market Crash resilience scoring (Mission 2).
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from dataclasses import dataclass
from typing import Any, Protocol


class MarketActionProtocol(Protocol):
    action_type: str
    drawdown_pct: float
    timestamp_offset_ms: int


@dataclass(frozen=True, slots=True)
class Mission2Result:
    """Calculated metrics for Mission 2 (Market Crash Simulation)."""

    panic_selling_index: float  # 0.0 - 100.0 (0 = calm diamond hands, 100 = instant panic)
    drawdown_tolerance_pct: float  # Max % drawdown survived without selling
    emotional_resilience_score: float  # 0.0 - 100.0
    market_confidence_score: float  # 0.0 - 100.0
    jitter_penalty: float  # 0.0 - 50.0


def calculate_mission_2_metrics(
    actions: list[Any],
    final_portfolio_val: float,
    panic_sold_at_pct: float | None,
    total_latency_ms: int,
    jitter_clicks: int = 0,
) -> Mission2Result:
    """Calculates panic selling index, drawdown tolerance, and emotional resilience.

    Args:
        actions: Sequence of action records with action_type ('hold', 'panic_sell', 'buy_dip', 'rebalance')
        final_portfolio_val: Ending portfolio value
        panic_sold_at_pct: Market drawdown percentage at which user panic-sold (e.g. -15.0), or None
        total_latency_ms: Duration in milliseconds spent on the crash canvas
        jitter_clicks: Rapid erratic clicks count

    Returns:
        Mission2Result with validated scores.
    """
    max_market_drawdown = 38.0  # Max crash drawdown in game scenario

    # 1. Panic Selling Index (PSI)
    if panic_sold_at_pct is not None:
        # User capitulated and panic sold
        abs_panic_drawdown = abs(panic_sold_at_pct)
        # Panicking at small drawdown (-5% to -15%) is extreme panic (PSI 80-100)
        # Panicking at deep drawdown (-30% to -38%) is delayed capitulation (PSI 55-75)
        raw_psi = 100.0 - (abs_panic_drawdown / max_market_drawdown * 35.0)
        psi = max(55.0, min(100.0, raw_psi))
        drawdown_tolerance = abs_panic_drawdown
    else:
        # User held through the entire market drop
        psi = 10.0
        drawdown_tolerance = max_market_drawdown

    # Analyze proactive actions (buying the dip, rebalancing)
    dip_buys = 0
    rebalances = 0
    holds = 0

    for action in actions:
        action_type = getattr(action, "action_type", None) or (
            action.get("action_type") if isinstance(action, dict) else ""
        )
        drawdown = getattr(action, "drawdown_pct", 0.0) or (
            action.get("drawdown_pct", 0.0) if isinstance(action, dict) else 0.0
        )

        if action_type == "buy_dip":
            dip_buys += 1
            if abs(drawdown) >= 20.0:
                psi = max(0.0, psi - 8.0)
        elif action_type == "rebalance":
            rebalances += 1
        elif action_type == "hold":
            holds += 1

    # Jitter penalty (erratic panic clicking)
    jitter_penalty = min(30.0, jitter_clicks * 5.0)
    psi = min(100.0, psi + jitter_penalty * 0.5)

    # 2. Emotional Resilience Score (ERS)
    base_resilience = 100.0 - psi
    resilience_score = max(0.0, min(100.0, base_resilience - jitter_penalty * 0.5))

    # 3. Market Confidence Score
    confidence_base = 50.0
    if dip_buys > 0:
        confidence_base += 30.0 + min(15.0, dip_buys * 5.0)
    elif panic_sold_at_pct is None and holds > 0:
        confidence_base += 20.0
    else:
        confidence_base -= 25.0

    if panic_sold_at_pct is not None:
        confidence_base -= 20.0

    market_confidence = max(0.0, min(100.0, confidence_base))

    return Mission2Result(
        panic_selling_index=round(psi, 2),
        drawdown_tolerance_pct=round(drawdown_tolerance, 2),
        emotional_resilience_score=round(resilience_score, 2),
        market_confidence_score=round(market_confidence, 2),
        jitter_penalty=round(jitter_penalty, 2),
    )
