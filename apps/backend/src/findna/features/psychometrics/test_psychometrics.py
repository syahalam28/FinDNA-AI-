"""Unit tests for Pure Psychometrics Engines (Mission 1-4 & Synthesis Engine)."""

from findna.features.psychometrics.budgeting import (
    calculate_mission_4_metrics,
)
from findna.features.psychometrics.discounting import (
    calculate_mission_3_metrics,
)
from findna.features.psychometrics.panic_selling import (
    calculate_mission_2_metrics,
)
from findna.features.psychometrics.prospect_theory import (
    calculate_mission_1_metrics,
)
from findna.features.psychometrics.scoring_engine import (
    synthesize_psychometric_profile,
)
from findna.schemas.base import ArchetypeEnum, CognitiveBiasEnum, RiskLevelEnum
from findna.schemas.missions import (
    BudgetAllocation,
    DelayedChoiceRecord,
    MarketActionRecord,
)


class TestProspectTheoryEngine:
    def test_risk_seeking_gambler(self) -> None:
        """User chooses gambles in gain & loss domains and accepts aggressive multipliers."""
        res = calculate_mission_1_metrics(
            round_1_choice="option_b_gamble",
            round_2_choice="option_b_gamble_loss",
            round_3_accepted_ratios=[1.25, 1.5, 2.0],
            total_latency_ms=1200,
            hover_switches=0,
        )
        assert res.risk_tolerance_score >= 80.0
        assert res.loss_aversion_lambda <= 2.8
        assert res.hesitation_index <= 10.0

    def test_extreme_loss_averse_saver(self) -> None:
        """User avoids all gambles and refuses mixed bets."""
        res = calculate_mission_1_metrics(
            round_1_choice="option_a_guaranteed",
            round_2_choice="option_a_guaranteed_loss",
            round_3_accepted_ratios=[],
            total_latency_ms=8000,
            hover_switches=4,
        )
        assert res.risk_tolerance_score <= 30.0
        assert res.loss_aversion_lambda >= 3.5
        assert res.hesitation_index >= 50.0


class TestPanicSellingEngine:
    def test_diamond_hands_buy_dip(self) -> None:
        """User holds through -38% drop and buys the dip at the trough."""
        actions = [
            MarketActionRecord(action_type="hold", drawdown_pct=-10.0, timestamp_offset_ms=1000),
            MarketActionRecord(action_type="buy_dip", drawdown_pct=-35.0, timestamp_offset_ms=4000),
            MarketActionRecord(action_type="hold", drawdown_pct=-38.0, timestamp_offset_ms=5000),
        ]
        res = calculate_mission_2_metrics(
            actions=actions,
            final_portfolio_val=12500.0,
            panic_sold_at_pct=None,
            total_latency_ms=6000,
            jitter_clicks=0,
        )
        assert res.panic_selling_index <= 10.0
        assert res.drawdown_tolerance_pct == 38.0
        assert res.emotional_resilience_score >= 85.0
        assert res.market_confidence_score >= 80.0

    def test_early_panic_seller(self) -> None:
        """User sells early at -10% drop with high jitter clicks."""
        actions = [
            MarketActionRecord(
                action_type="panic_sell", drawdown_pct=-10.0, timestamp_offset_ms=1500
            ),
        ]
        res = calculate_mission_2_metrics(
            actions=actions,
            final_portfolio_val=8900.0,
            panic_sold_at_pct=-10.0,
            total_latency_ms=2000,
            jitter_clicks=5,
        )
        assert res.panic_selling_index >= 75.0
        assert res.emotional_resilience_score <= 35.0
        assert res.jitter_penalty > 0.0


class TestDiscountingEngine:
    def test_patient_compounder(self) -> None:
        """User delays gratification on all time horizons."""
        choices = [
            DelayedChoiceRecord(
                delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="delayed"
            ),
            DelayedChoiceRecord(
                delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="delayed"
            ),
            DelayedChoiceRecord(
                delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="delayed"
            ),
            DelayedChoiceRecord(
                delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="delayed"
            ),
        ]
        res = calculate_mission_3_metrics(choices=choices, total_dwell_time_ms=12000)
        assert res.hyperbolic_k <= 0.05
        assert res.present_bias_beta >= 0.95
        assert res.time_horizon_score >= 85.0

    def test_present_biased_instant(self) -> None:
        """User chooses instant cash at every opportunity."""
        choices = [
            DelayedChoiceRecord(
                delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="instant"
            ),
            DelayedChoiceRecord(
                delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="instant"
            ),
            DelayedChoiceRecord(
                delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="instant"
            ),
            DelayedChoiceRecord(
                delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="instant"
            ),
        ]
        res = calculate_mission_3_metrics(choices=choices, total_dwell_time_ms=3000)
        assert res.present_bias_beta <= 0.70
        assert res.time_horizon_score <= 30.0


class TestBudgetingEngine:
    def test_ideal_50_30_20_allocation(self) -> None:
        """User aligns with healthy 50/30/20 proportions with emergency fund."""
        alloc = BudgetAllocation(
            needs_pct=50.0, wants_pct=25.0, savings_pct=15.0, investments_pct=10.0
        )
        res = calculate_mission_4_metrics(
            allocation=alloc,
            shock_handling_strategy="emergency_cash",
            remaining_emergency_fund=2500.0,
            total_latency_ms=5000,
        )
        assert res.financial_discipline_score >= 85.0
        assert res.emergency_preparedness_ratio >= 80.0
        assert res.debt_avoidance_score == 100.0

    def test_debt_prone_lifestyle(self) -> None:
        """User overspends on wants and charges emergency to credit card."""
        alloc = BudgetAllocation(
            needs_pct=40.0, wants_pct=55.0, savings_pct=5.0, investments_pct=0.0
        )
        res = calculate_mission_4_metrics(
            allocation=alloc,
            shock_handling_strategy="credit_card",
            remaining_emergency_fund=200.0,
            total_latency_ms=7000,
        )
        assert res.financial_discipline_score <= 50.0
        assert res.emergency_preparedness_ratio <= 35.0
        assert res.debt_avoidance_score <= 30.0


class TestScoringEngineSynthesis:
    def test_calculated_strategist_synthesis(self) -> None:
        m1 = calculate_mission_1_metrics(
            "option_b_gamble", "option_b_gamble_loss", [1.25, 1.5], 1500, 0
        )
        m2 = calculate_mission_2_metrics(
            [
                MarketActionRecord(
                    action_type="buy_dip", drawdown_pct=-35.0, timestamp_offset_ms=3000
                )
            ],
            12000.0,
            None,
            4000,
            0,
        )
        m3 = calculate_mission_3_metrics(
            [
                DelayedChoiceRecord(
                    delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="delayed"
                ),
            ],
            15000,
        )
        m4 = calculate_mission_4_metrics(
            BudgetAllocation(
                needs_pct=50.0, wants_pct=20.0, savings_pct=10.0, investments_pct=20.0
            ),
            "emergency_cash",
            2800.0,
            6000,
        )

        res = synthesize_psychometric_profile(m1, m2, m3, m4)
        assert res.archetype == ArchetypeEnum.CALCULATED_STRATEGIST
        assert res.suitability_risk_tier in {RiskLevelEnum.GROWTH, RiskLevelEnum.AGGRESSIVE}
        assert len(res.key_strengths) >= 2
        assert len(res.potential_blindspots) >= 2
        assert CognitiveBiasEnum.PANIC_PRONE not in res.radar_scores.cognitive_biases

    def test_cautious_preserver_synthesis(self) -> None:
        m1 = calculate_mission_1_metrics(
            "option_a_guaranteed", "option_a_guaranteed_loss", [], 8000, 3
        )
        m2 = calculate_mission_2_metrics(
            [
                MarketActionRecord(
                    action_type="panic_sell", drawdown_pct=-10.0, timestamp_offset_ms=1000
                )
            ],
            8500.0,
            -10.0,
            3000,
            4,
        )
        m3 = calculate_mission_3_metrics(
            [
                DelayedChoiceRecord(
                    delay_months=1, present_val=1000.0, future_val=1050.0, chosen_option="instant"
                ),
                DelayedChoiceRecord(
                    delay_months=6, present_val=1000.0, future_val=1300.0, chosen_option="instant"
                ),
                DelayedChoiceRecord(
                    delay_months=12, present_val=1000.0, future_val=1800.0, chosen_option="delayed"
                ),
                DelayedChoiceRecord(
                    delay_months=60, present_val=1000.0, future_val=5000.0, chosen_option="instant"
                ),
            ],
            4000,
        )
        m4 = calculate_mission_4_metrics(
            BudgetAllocation(needs_pct=50.0, wants_pct=10.0, savings_pct=38.0, investments_pct=2.0),
            "emergency_cash",
            3000.0,
            4000,
        )

        res = synthesize_psychometric_profile(
            m1,
            m2,
            m3,
            m4,
            m4_allocation={"savings_pct": 38.0, "investments_pct": 2.0},
            panic_sold=True,
        )
        assert res.archetype == ArchetypeEnum.CAUTIOUS_PRESERVER
        assert res.suitability_risk_tier in {RiskLevelEnum.CONSERVATIVE, RiskLevelEnum.MODERATE}
        assert CognitiveBiasEnum.LOSS_AVERSION in res.radar_scores.cognitive_biases
        assert CognitiveBiasEnum.PANIC_PRONE in res.radar_scores.cognitive_biases
        assert CognitiveBiasEnum.CASH_HOARDER in res.radar_scores.cognitive_biases
