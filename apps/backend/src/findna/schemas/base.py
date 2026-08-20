"""Base Enums and Shared Schemas."""

from enum import StrEnum


class ArchetypeEnum(StrEnum):
    CALCULATED_STRATEGIST = "The Calculated Strategist"
    CAUTIOUS_PRESERVER = "The Cautious Preserver"
    DYNAMIC_VISIONARY = "The Dynamic Visionary"
    DISCIPLINED_BUILDER = "The Disciplined Builder"
    IMPULSIVE_OPPORTUNIST = "The Impulsive Opportunist"
    BALANCED_EXPLORER = "The Balanced Explorer"


class CognitiveBiasEnum(StrEnum):
    LOSS_AVERSION = "LOSS_AVERSION"
    PRESENT_BIAS = "PRESENT_BIAS"
    FOMO_SUSCEPTIBLE = "FOMO_SUSCEPTIBLE"
    PANIC_PRONE = "PANIC_PRONE"
    OVER_CONSERVATIVE = "OVER_CONSERVATIVE"
    CASH_HOARDER = "CASH_HOARDER"
    HERD_MENTALITY = "HERD_MENTALITY"
    HYPERBOLIC_DISCOUNTER = "HYPERBOLIC_DISCOUNTER"


class RiskLevelEnum(StrEnum):
    CONSERVATIVE = "Conservative"
    MODERATE = "Moderate"
    BALANCED = "Balanced"
    GROWTH = "Growth"
    AGGRESSIVE = "Aggressive"


class ProductCategoryEnum(StrEnum):
    SAVINGS_DEPOSIT = "Savings & Fixed Deposits"
    UNIT_TRUST = "Unit Trusts & Mutual Funds"
    STRUCTURED_INVESTMENT = "Structured Investments"
    RETIREMENT_SCHEME = "Retirement & PRS"
    ISLAMIC_WEALTH = "Islamic Wealth & Sukuk"
    MICRO_INVESTMENT = "Goal Savings & Micro-Investing"


class MissionStatusEnum(StrEnum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
