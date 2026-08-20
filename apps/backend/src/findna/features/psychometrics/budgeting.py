"""
Pure mathematical functions for Budgeting, Financial Discipline & Shock Resilience (Mission 4).
Pure functions: Input -> Output, 0 side effects, 0 I/O.
"""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class Mission4Result:
    """Calculated metrics for Mission 4 (Lifestyle & Shock Simulator)."""

    financial_discipline_score: float  # 0.0 - 100.0 (FDS)
    emergency_preparedness_ratio: float  # 0.0 - 100.0 (EPR)
    budget_deviation_score: float  # Absolute distance from 50/30/20 benchmark
    debt_avoidance_score: float  # 0.0 - 100.0
    wealth_building_rate: float  # % savings + investments


def calculate_mission_4_metrics(
    allocation: Any,
    shock_handling_strategy: str,
    remaining_emergency_fund: float,
    total_latency_ms: int,
) -> Mission4Result:
    """Calculates financial discipline score (FDS) and emergency preparedness ratio (EPR).

    Benchmark (50/30/20 Rule):
    - Needs: 50%
    - Wants: 30%
    - Savings + Investments (Wealth): 20%

    Args:
        allocation: BudgetAllocation object or dict with needs_pct, wants_pct, savings_pct, investments_pct
        shock_handling_strategy: 'emergency_cash', 'credit_card', or 'liquidate_investments'
        remaining_emergency_fund: Remaining cash buffer after financial shock event
        total_latency_ms: Decision duration in ms

    Returns:
        Mission4Result with validated metrics.
    """
    needs = float(
        getattr(allocation, "needs_pct", 0.0)
        or (allocation.get("needs_pct", 0.0) if isinstance(allocation, dict) else 0.0)
    )
    wants = float(
        getattr(allocation, "wants_pct", 0.0)
        or (allocation.get("wants_pct", 0.0) if isinstance(allocation, dict) else 0.0)
    )
    savings = float(
        getattr(allocation, "savings_pct", 0.0)
        or (allocation.get("savings_pct", 0.0) if isinstance(allocation, dict) else 0.0)
    )
    investments = float(
        getattr(allocation, "investments_pct", 0.0)
        or (allocation.get("investments_pct", 0.0) if isinstance(allocation, dict) else 0.0)
    )

    # Normalize if total != 100
    total_alloc = needs + wants + savings + investments
    if total_alloc > 0 and abs(total_alloc - 100.0) > 0.1:
        needs = (needs / total_alloc) * 100.0
        wants = (wants / total_alloc) * 100.0
        savings = (savings / total_alloc) * 100.0
        investments = (investments / total_alloc) * 100.0

    wealth_rate = savings + investments

    # 1. Budget Deviation from 50/30/20 Rule
    # Benchmark: Needs 50, Wants <= 30, Wealth >= 20
    deviation = (
        abs(needs - 50.0) * 0.4 + max(0.0, wants - 30.0) * 0.8 + max(0.0, 20.0 - wealth_rate) * 0.8
    )

    # 2. Financial Discipline Score (FDS)
    fds_base = 100.0 - deviation

    # Wants penalty
    if wants > 40.0:
        fds_base -= (wants - 40.0) * 1.5

    # Shock strategy impact
    if shock_handling_strategy == "emergency_cash":
        strategy_mod = 10.0
        debt_avoidance = 100.0
    elif shock_handling_strategy == "liquidate_investments":
        strategy_mod = -5.0
        debt_avoidance = 70.0
    elif shock_handling_strategy == "credit_card":
        strategy_mod = -25.0
        debt_avoidance = 25.0
    else:
        strategy_mod = 0.0
        debt_avoidance = 50.0

    fds = max(0.0, min(100.0, fds_base + strategy_mod))

    # 3. Emergency Preparedness Ratio (EPR)
    # Target baseline buffer is >= 2000 MYR
    fund_score = min(70.0, (remaining_emergency_fund / 3000.0) * 70.0)
    epr = max(
        0.0, min(100.0, fund_score + (30.0 if shock_handling_strategy == "emergency_cash" else 5.0))
    )

    return Mission4Result(
        financial_discipline_score=round(fds, 2),
        emergency_preparedness_ratio=round(epr, 2),
        budget_deviation_score=round(deviation, 2),
        debt_avoidance_score=round(debt_avoidance, 2),
        wealth_building_rate=round(wealth_rate, 2),
    )
