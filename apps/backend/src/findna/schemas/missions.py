"""Mission Payloads and Submission Request Schemas."""

from pydantic import BaseModel, ConfigDict, Field


class Mission1Payload(BaseModel):
    """Treasure Choice: Baseline vs Loss Gambles & Asymmetric Bets (Prospect Theory)."""

    model_config = ConfigDict(frozen=True)
    round_1_choice: str = Field(..., description="'option_a_guaranteed' or 'option_b_gamble'")
    round_2_choice: str = Field(
        ..., description="'option_a_guaranteed_loss' or 'option_b_gamble_loss'"
    )
    round_3_accepted_ratios: list[float] = Field(
        ..., description="List of accepted gamble multiplier ratios (e.g. [1.25, 2.0])"
    )
    total_latency_ms: int = Field(..., ge=0)
    hover_switches: int = Field(default=0, ge=0)


class MarketActionRecord(BaseModel):
    model_config = ConfigDict(frozen=True)
    action_type: str = Field(..., description="'hold' | 'panic_sell' | 'buy_dip' | 'rebalance'")
    drawdown_pct: float = Field(
        ..., description="Market drawdown at moment of action (-5.0 to -38.0)"
    )
    timestamp_offset_ms: int = Field(..., ge=0)


class Mission2Payload(BaseModel):
    """Market Crash: Live Ticker Shock Response & Panic Index."""

    model_config = ConfigDict(frozen=True)
    actions: list[MarketActionRecord] = Field(..., min_length=1)
    final_portfolio_val: float = Field(..., ge=0.0)
    panic_sold_at_pct: float | None = Field(
        default=None, description="Drawdown % when panicked, if any"
    )
    total_latency_ms: int = Field(..., ge=0)
    jitter_clicks: int = Field(default=0, ge=0)


class DelayedChoiceRecord(BaseModel):
    model_config = ConfigDict(frozen=True)
    delay_months: int = Field(..., ge=0)
    present_val: float = Field(..., ge=0.0)
    future_val: float = Field(..., ge=0.0)
    chosen_option: str = Field(..., description="'instant' or 'delayed'")


class Mission3Payload(BaseModel):
    """Delayed Reward: Intertemporal Discounting & Compound Patience."""

    model_config = ConfigDict(frozen=True)
    choices: list[DelayedChoiceRecord] = Field(..., min_length=4)
    total_dwell_time_ms: int = Field(..., ge=0)


class BudgetAllocation(BaseModel):
    model_config = ConfigDict(frozen=True)
    needs_pct: float = Field(..., ge=0.0, le=100.0)
    wants_pct: float = Field(..., ge=0.0, le=100.0)
    savings_pct: float = Field(..., ge=0.0, le=100.0)
    investments_pct: float = Field(..., ge=0.0, le=100.0)


class Mission4Payload(BaseModel):
    """Lifestyle Simulator: 50/30/20 Budgeting & Financial Shock Handling."""

    model_config = ConfigDict(frozen=True)
    allocation: BudgetAllocation
    shock_handling_strategy: str = Field(
        ..., description="'emergency_cash' | 'credit_card' | 'liquidate_investments'"
    )
    remaining_emergency_fund: float = Field(..., ge=0.0)
    total_latency_ms: int = Field(..., ge=0)


class AssessmentSubmissionRequest(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str = Field(..., description="Assessment session ID")
    user_id: str = Field(..., description="User ID")
    mission_1: Mission1Payload
    mission_2: Mission2Payload
    mission_3: Mission3Payload
    mission_4: Mission4Payload
