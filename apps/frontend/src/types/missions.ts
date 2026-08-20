/**
 * Behavioral Mission Payloads, Telemetry, and Assessment Submission Types.
 */
import { MissionStatusEnum } from "./base";

export interface MissionMetadata {
  mission_id: string;
  title: string;
  subtitle: string;
  status: MissionStatusEnum;
  estimated_duration_sec: number;
}

export interface AssessmentStartRequest {
  user_id: string;
  user_name?: string;
  referral_source?: string;
}

export interface AssessmentStartResponse {
  session_id: string;
  user_id: string;
  created_at: string;
  missions: MissionMetadata[];
}

export interface TelemetryEvent {
  session_id: string;
  mission_id: string;
  event_type: string;
  latency_ms: number;
  payload: Record<string, unknown>;
  client_timestamp?: string;
}

export interface TelemetryIngestResponse {
  status: string;
  events_recorded: number;
  correlation_id: string;
}

/* --- Mission 1: Treasure Choice --- */
export interface Mission1Payload {
  round_1_choice: "option_a_guaranteed" | "option_b_gamble" | string;
  round_2_choice: "option_a_guaranteed_loss" | "option_b_gamble_loss" | string;
  round_3_accepted_ratios: number[];
  total_latency_ms: number;
  hover_switches: number;
}

/* --- Mission 2: Market Crash Simulation --- */
export interface MarketActionRecord {
  action_type: "hold" | "panic_sell" | "buy_dip" | "rebalance" | string;
  drawdown_pct: number;
  timestamp_offset_ms: number;
}

export interface Mission2Payload {
  actions: MarketActionRecord[];
  final_portfolio_val: number;
  panic_sold_at_pct: number | null;
  total_latency_ms: number;
  jitter_clicks: number;
}

/* --- Mission 3: Delayed Reward Challenge --- */
export interface DelayedChoiceRecord {
  delay_months: number;
  present_val: number;
  future_val: number;
  chosen_option: "instant" | "delayed" | string;
}

export interface Mission3Payload {
  choices: DelayedChoiceRecord[];
  total_dwell_time_ms: number;
}

/* --- Mission 4: Lifestyle Simulator --- */
export interface BudgetAllocation {
  needs_pct: number;
  wants_pct: number;
  savings_pct: number;
  investments_pct: number;
}

export interface Mission4Payload {
  allocation: BudgetAllocation;
  shock_handling_strategy: "emergency_cash" | "credit_card" | "liquidate_investments" | string;
  remaining_emergency_fund: number;
  total_latency_ms: number;
}

/* --- Full Assessment Submission --- */
export interface AssessmentSubmissionRequest {
  session_id: string;
  user_id: string;
  mission_1: Mission1Payload;
  mission_2: Mission2Payload;
  mission_3: Mission3Payload;
  mission_4: Mission4Payload;
}
