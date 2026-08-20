"""
CIMB Product Catalog & BNM Suitability Rules.
Immutable static seed catalog matching db_contracts.md and regulatory constraints.
"""

from dataclasses import dataclass, field
from typing import Any

from findna.schemas.base import ArchetypeEnum, ProductCategoryEnum, RiskLevelEnum


@dataclass(frozen=True, slots=True)
class CIMBProductDef:
    """Product definition in CIMB Wealth catalog."""

    id: str
    product_code: str
    name: str
    category: ProductCategoryEnum
    risk_level: RiskLevelEnum
    min_investment_myr: float
    expected_return_pa: float | None
    description: str
    features: list[str] = field(default_factory=list)
    target_archetypes: list[ArchetypeEnum] = field(default_factory=list)
    cimb_url: str = "https://www.cimb.com.my/wealth"
    is_active: bool = True
    suitability_rules: dict[str, Any] = field(default_factory=dict)


CIMB_PRODUCT_CATALOG: list[CIMBProductDef] = [
    CIMBProductDef(
        id="prod_octo_saver",
        product_code="CIMB-OCTO-SAVER",
        name="CIMB OctoSavers Account-i",
        category=ProductCategoryEnum.SAVINGS_DEPOSIT,
        risk_level=RiskLevelEnum.CONSERVATIVE,
        min_investment_myr=100.0,
        expected_return_pa=3.10,
        description="Digital Shariah-compliant high-yield savings account with instant liquidity and monthly profit crediting.",
        features=[
            "PIDM protected up to RM250,000",
            "Zero lock-in period with daily profit calculation",
            "Seamless CIMB OCTO App gamified goal tracking",
        ],
        target_archetypes=[
            ArchetypeEnum.CAUTIOUS_PRESERVER,
            ArchetypeEnum.BALANCED_EXPLORER,
            ArchetypeEnum.IMPULSIVE_OPPORTUNIST,
        ],
        suitability_rules={
            "min_risk_appetite": 0.0,
            "max_risk_appetite": 100.0,
            "requires_emergency_buffer": False,
        },
        cimb_url="https://www.cimb.com.my/en/personal/day-to-day-banking/accounts/savings-accounts/cimb-octosavers-account-i.html",
    ),
    CIMBProductDef(
        id="prod_principal_asia_growth",
        product_code="CIMB-UT-ASIA-GROWTH",
        name="Principal Asia Pacific Dynamic Growth Fund",
        category=ProductCategoryEnum.UNIT_TRUST,
        risk_level=RiskLevelEnum.GROWTH,
        min_investment_myr=500.0,
        expected_return_pa=9.50,
        description="Flagship equity growth unit trust capturing high-conviction opportunities across Asia-Pacific technology and consumer sectors.",
        features=[
            "Actively managed regional diversification",
            "Exposure to semiconductor, AI, and consumer megatrends",
            "Regular dollar-cost averaging (DCA) enabled from RM100/mo",
        ],
        target_archetypes=[
            ArchetypeEnum.CALCULATED_STRATEGIST,
            ArchetypeEnum.DYNAMIC_VISIONARY,
            ArchetypeEnum.DISCIPLINED_BUILDER,
        ],
        suitability_rules={
            "min_risk_appetite": 55.0,
            "min_time_horizon": 50.0,
            "requires_emergency_buffer": True,
        },
        cimb_url="https://www.cimb.com.my/en/personal/investments/unit-trusts/funds.html",
    ),
    CIMBProductDef(
        id="prod_structured_autocallable",
        product_code="CIMB-SI-AUTOCALL",
        name="CIMB Structured Equity Autocallable Notes",
        category=ProductCategoryEnum.STRUCTURED_INVESTMENT,
        risk_level=RiskLevelEnum.AGGRESSIVE,
        min_investment_myr=50000.0,
        expected_return_pa=7.20,
        description="High-net-worth bespoke structured note providing enhanced coupon yield linked to leading global indices with early redemption triggers.",
        features=[
            "Asymmetric yield enhancement in range-bound markets",
            "Quarterly autocall observation triggers",
            "Tailored for sophisticated and high risk-appetite investors",
        ],
        target_archetypes=[
            ArchetypeEnum.CALCULATED_STRATEGIST,
            ArchetypeEnum.DYNAMIC_VISIONARY,
        ],
        suitability_rules={
            "min_risk_appetite": 70.0,
            "min_emotional_resilience": 60.0,
            "sophisticated_investor": True,
        },
        cimb_url="https://www.cimb.com.my/en/personal/investments/structured-investments.html",
    ),
    CIMBProductDef(
        id="prod_prs_islamic_balanced",
        product_code="CIMB-PRS-BALANCED",
        name="Principal Islamic PRS Plus Balanced Fund",
        category=ProductCategoryEnum.RETIREMENT_SCHEME,
        risk_level=RiskLevelEnum.BALANCED,
        min_investment_myr=100.0,
        expected_return_pa=6.00,
        description="Private Retirement Scheme with annual RM3,000 tax relief, dynamically balancing Shariah equities and sukuk for long-term compound wealth.",
        features=[
            "Up to RM3,000 personal income tax relief annually",
            "Shariah-compliant balanced asset allocation",
            "Structured multi-year retirement accumulation",
        ],
        target_archetypes=[
            ArchetypeEnum.DISCIPLINED_BUILDER,
            ArchetypeEnum.BALANCED_EXPLORER,
            ArchetypeEnum.CAUTIOUS_PRESERVER,
        ],
        suitability_rules={"min_time_horizon": 40.0, "requires_emergency_buffer": False},
        cimb_url="https://www.cimb.com.my/en/personal/investments/private-retirement-scheme.html",
    ),
    CIMBProductDef(
        id="prod_sukuk_al_ijarah",
        product_code="CIMB-ISLAMIC-SUKUK",
        name="CIMB Islamic Global Sukuk Fund",
        category=ProductCategoryEnum.ISLAMIC_WEALTH,
        risk_level=RiskLevelEnum.MODERATE,
        min_investment_myr=1000.0,
        expected_return_pa=4.80,
        description="Defensive Shariah-compliant global fixed income fund investing in sovereign and investment-grade corporate sukuk for consistent income distributions.",
        features=[
            "Semi-annual dividend distribution track record",
            "Lower volatility relative to equities",
            "Strong downside protection during market drawdowns",
        ],
        target_archetypes=[
            ArchetypeEnum.CAUTIOUS_PRESERVER,
            ArchetypeEnum.DISCIPLINED_BUILDER,
            ArchetypeEnum.BALANCED_EXPLORER,
        ],
        suitability_rules={"min_risk_appetite": 20.0, "max_loss_aversion": 90.0},
        cimb_url="https://www.cimb.com.my/en/personal/investments/islamic-investments.html",
    ),
    CIMBProductDef(
        id="prod_goal_save_micro",
        product_code="CIMB-MICRO-GOALSAVE",
        name="CIMB Goal Save-i Micro Stash",
        category=ProductCategoryEnum.MICRO_INVESTMENT,
        risk_level=RiskLevelEnum.CONSERVATIVE,
        min_investment_myr=10.0,
        expected_return_pa=3.40,
        description="Automated micro-saving tool rounding up daily transactions into a dedicated high-yield emergency buffer stash.",
        features=[
            "Automated spare-change round-up rule",
            "Instant goal milestone visualization",
            "Zero minimum lock-in with penalty-free withdrawals",
        ],
        target_archetypes=[
            ArchetypeEnum.IMPULSIVE_OPPORTUNIST,
            ArchetypeEnum.CAUTIOUS_PRESERVER,
            ArchetypeEnum.BALANCED_EXPLORER,
        ],
        suitability_rules={"min_risk_appetite": 0.0},
        cimb_url="https://www.cimb.com.my/en/personal/day-to-day-banking/accounts/savings-accounts.html",
    ),
    CIMBProductDef(
        id="prod_principal_global_titans",
        product_code="CIMB-UT-GLOBAL-TITANS",
        name="Principal Global Titans Fund",
        category=ProductCategoryEnum.UNIT_TRUST,
        risk_level=RiskLevelEnum.GROWTH,
        min_investment_myr=1000.0,
        expected_return_pa=10.20,
        description="Global powerhouse equity fund investing in the world's leading market leaders across US, Europe, and Asia.",
        features=[
            "High long-term capital appreciation potential",
            "Exposure to world-class blue-chip global franchises",
            "Convenient currency-hedged and unhedged classes",
        ],
        target_archetypes=[
            ArchetypeEnum.CALCULATED_STRATEGIST,
            ArchetypeEnum.DYNAMIC_VISIONARY,
        ],
        suitability_rules={"min_risk_appetite": 65.0, "min_time_horizon": 60.0},
        cimb_url="https://www.cimb.com.my/en/personal/investments/unit-trusts/funds.html",
    ),
    CIMBProductDef(
        id="prod_structured_capital_protected",
        product_code="CIMB-SI-CAP-PROTECT",
        name="CIMB Gold & Commodity Market-Linked Protected Note",
        category=ProductCategoryEnum.STRUCTURED_INVESTMENT,
        risk_level=RiskLevelEnum.MODERATE,
        min_investment_myr=20000.0,
        expected_return_pa=4.50,
        description="100% principal capital-protected investment linked to gold commodity upside, ideal for cautious investors seeking inflation hedge.",
        features=[
            "100% capital protection at maturity by CIMB Bank",
            "Participation in precious metals commodity upside",
            "Pre-defined tenure with defensive return profile",
        ],
        target_archetypes=[
            ArchetypeEnum.CAUTIOUS_PRESERVER,
            ArchetypeEnum.BALANCED_EXPLORER,
            ArchetypeEnum.DISCIPLINED_BUILDER,
        ],
        suitability_rules={"min_risk_appetite": 30.0, "requires_capital_guarantee": True},
        cimb_url="https://www.cimb.com.my/en/personal/investments/structured-investments.html",
    ),
]
