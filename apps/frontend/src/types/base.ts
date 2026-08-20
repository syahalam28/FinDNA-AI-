/**
 * Base domain enums and constants matching FinDNA Backend schemas.
 */

export enum ArchetypeEnum {
  CALCULATED_STRATEGIST = "The Calculated Strategist",
  CAUTIOUS_PRESERVER = "The Cautious Preserver",
  DYNAMIC_VISIONARY = "The Dynamic Visionary",
  DISCIPLINED_BUILDER = "The Disciplined Builder",
  IMPULSIVE_OPPORTUNIST = "The Impulsive Opportunist",
  BALANCED_EXPLORER = "The Balanced Explorer",
}

export type ArchetypeId =
  | "the_calculated_strategist"
  | "the_cautious_preserver"
  | "the_dynamic_visionary"
  | "the_disciplined_builder"
  | "the_impulsive_opportunist"
  | "the_balanced_explorer";

export enum CognitiveBiasEnum {
  LOSS_AVERSION = "LOSS_AVERSION",
  PRESENT_BIAS = "PRESENT_BIAS",
  FOMO_SUSCEPTIBLE = "FOMO_SUSCEPTIBLE",
  PANIC_PRONE = "PANIC_PRONE",
  OVER_CONSERVATIVE = "OVER_CONSERVATIVE",
  CASH_HOARDER = "CASH_HOARDER",
  HERD_MENTALITY = "HERD_MENTALITY",
  HYPERBOLIC_DISCOUNTER = "HYPERBOLIC_DISCOUNTER",
}

export enum RiskLevelEnum {
  CONSERVATIVE = "Conservative",
  MODERATE = "Moderate",
  BALANCED = "Balanced",
  GROWTH = "Growth",
  AGGRESSIVE = "Aggressive",
}

export enum ProductCategoryEnum {
  SAVINGS_DEPOSIT = "Savings & Fixed Deposits",
  UNIT_TRUST = "Unit Trusts & Mutual Funds",
  STRUCTURED_INVESTMENT = "Structured Investments",
  RETIREMENT_SCHEME = "Retirement & PRS",
  ISLAMIC_WEALTH = "Islamic Wealth & Sukuk",
  MICRO_INVESTMENT = "Goal Savings & Micro-Investing",
}

export enum MissionStatusEnum {
  NOT_STARTED = "not_started",
  IN_PROGRESS = "in_progress",
  COMPLETED = "completed",
}

export interface ArchetypeProfile {
  id: ArchetypeId;
  name: string;
  tagline: string;
  badge_color: string;
  glow_color: string;
  accent_border: string;
  risk_tier: string;
  badge_variant: "strategist" | "preserver" | "visionary" | "builder" | "opportunist" | "explorer";
  description: string;
  strengths: string[];
  blindspots: string[];
  primary_bias: string;
  recommended_allocation: {
    growth_equities_pct: number;
    fixed_income_sukuk_pct: number;
    cash_liquidity_pct: number;
  };
}

export const ARCHETYPE_META: Record<ArchetypeEnum, ArchetypeProfile> = {
  [ArchetypeEnum.CALCULATED_STRATEGIST]: {
    id: "the_calculated_strategist",
    name: "The Calculated Strategist",
    tagline: "High-conviction visionary with analytical discipline and immense market composure",
    badge_color: "#F59E0B",
    glow_color: "rgba(245, 158, 11, 0.35)",
    accent_border: "border-amber-500/40",
    risk_tier: "Growth",
    badge_variant: "strategist",
    description:
      "You evaluate financial decisions through expected value, remain unfazed by short-term volatility, and deploy capital decisively during market corrections.",
    strengths: [
      "High drawdown resilience under steep market sell-offs",
      "Calculated asymmetric risk-reward mindset",
      "Disciplined long-term compounding patience",
    ],
    blindspots: [
      "May occasionally under-allocate to liquid cash buffers",
      "Risk of overconfidence during prolonged bull cycles",
    ],
    primary_bias: "Over-Optimization",
    recommended_allocation: {
      growth_equities_pct: 65,
      fixed_income_sukuk_pct: 25,
      cash_liquidity_pct: 10,
    },
  },
  [ArchetypeEnum.CAUTIOUS_PRESERVER]: {
    id: "the_cautious_preserver",
    name: "The Cautious Preserver",
    tagline: "Capital preservation guardian with meticulous risk management",
    badge_color: "#3B82F6",
    glow_color: "rgba(59, 130, 246, 0.35)",
    accent_border: "border-blue-500/40",
    risk_tier: "Conservative",
    badge_variant: "preserver",
    description:
      "You prioritize wealth protection above all else, favoring guaranteed yields, robust emergency cushions, and sleep-well-at-night stability.",
    strengths: [
      "Exceptional capital defense during black swan crashes",
      "Impeccable liquidity and emergency cash discipline",
      "Low susceptibility to speculative bubbles or FOMO",
    ],
    blindspots: [
      "High loss aversion may lead to cash drag against inflation",
      "Hesitation to seize discounted equity valuations",
    ],
    primary_bias: "Loss Aversion",
    recommended_allocation: {
      growth_equities_pct: 15,
      fixed_income_sukuk_pct: 55,
      cash_liquidity_pct: 30,
    },
  },
  [ArchetypeEnum.DYNAMIC_VISIONARY]: {
    id: "the_dynamic_visionary",
    name: "The Dynamic Visionary",
    tagline: "High-conviction growth pursuer targeting transformative multi-year megatrends",
    badge_color: "#10B981",
    glow_color: "rgba(16, 185, 129, 0.35)",
    accent_border: "border-emerald-500/40",
    risk_tier: "Aggressive",
    badge_variant: "visionary",
    description:
      "You thrive on high-growth opportunities, disruptive technology equities, and compound long-term horizons, viewing pullbacks as prime entry points.",
    strengths: [
      "Superb patience for multi-year compounding cycles",
      "Fearless dip buyer with high market conviction",
      "Proactive wealth builder targeting exponential returns",
    ],
    blindspots: [
      "Concentration risk in volatile thematic assets",
      "Tendency to downplay downside risk in deep bear markets",
    ],
    primary_bias: "Optimism Bias",
    recommended_allocation: {
      growth_equities_pct: 80,
      fixed_income_sukuk_pct: 15,
      cash_liquidity_pct: 5,
    },
  },
  [ArchetypeEnum.DISCIPLINED_BUILDER]: {
    id: "the_disciplined_builder",
    name: "The Disciplined Builder",
    tagline: "Methodical wealth architect utilizing consistent dollar-cost averaging and budgeting",
    badge_color: "#EC4899",
    glow_color: "rgba(236, 72, 153, 0.35)",
    accent_border: "border-pink-500/40",
    risk_tier: "Balanced",
    badge_variant: "builder",
    description:
      "You adhere strictly to 50/30/20 budget allocations, automate your monthly investments, and steadily accumulate assets with unwavering consistency.",
    strengths: [
      "Top-tier financial discipline and savings adherence",
      "Systematic DCA habit insulating from emotional trades",
      "Balanced portfolio diversification across asset classes",
    ],
    blindspots: [
      "Rigid rules may miss tactical short-term market opportunities",
      "Slow to adapt to dynamic interest rate shifts",
    ],
    primary_bias: "Status Quo Bias",
    recommended_allocation: {
      growth_equities_pct: 45,
      fixed_income_sukuk_pct: 40,
      cash_liquidity_pct: 15,
    },
  },
  [ArchetypeEnum.IMPULSIVE_OPPORTUNIST]: {
    id: "the_impulsive_opportunist",
    name: "The Impulsive Opportunist",
    tagline: "Agile, trend-sensitive trader seeking high-alpha momentum catalysts",
    badge_color: "#8B5CF6",
    glow_color: "rgba(139, 92, 246, 0.35)",
    accent_border: "border-purple-500/40",
    risk_tier: "High",
    badge_variant: "opportunist",
    description:
      "You act fast on emerging market trends and headline catalysts, with high agility but elevated susceptibility to panic reactions and FOMO.",
    strengths: [
      "Quick decision reflexes and rapid adaptability",
      "High openness to innovative and alternative investment products",
      "Strong motivation to actively grow net worth",
    ],
    blindspots: [
      "Panic selling during unexpected flash crash volatility",
      "Overtrading leading to friction costs and timing mistakes",
    ],
    primary_bias: "Present Bias / Panic Prone",
    recommended_allocation: {
      growth_equities_pct: 50,
      fixed_income_sukuk_pct: 35,
      cash_liquidity_pct: 15,
    },
  },
  [ArchetypeEnum.BALANCED_EXPLORER]: {
    id: "the_balanced_explorer",
    name: "The Balanced Explorer",
    tagline: "Pragmatic, holistic investor seeking optimal equilibrium between growth and stability",
    badge_color: "#06B6D4",
    glow_color: "rgba(6, 182, 212, 0.35)",
    accent_border: "border-cyan-500/40",
    risk_tier: "Moderate",
    badge_variant: "explorer",
    description:
      "You balance calculated growth with defensive buffers, actively exploring new opportunities while maintaining sensible risk guardrails.",
    strengths: [
      "Well-rounded psychometric balance across all 6 dimensions",
      "Adaptable investment strategy suitable for all market cycles",
      "Steady composure without extreme panic or euphoria",
    ],
    blindspots: [
      "Can suffer from analysis paralysis between competing options",
      "Moderate returns without distinct alpha tilt",
    ],
    primary_bias: "Decision Fatigue",
    recommended_allocation: {
      growth_equities_pct: 50,
      fixed_income_sukuk_pct: 35,
      cash_liquidity_pct: 15,
    },
  },
};
