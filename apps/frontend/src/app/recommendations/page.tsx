"use client";

import * as React from "react";
import Link from "next/link";
import { Bot, Layers, Sparkles } from "lucide-react";
import { ProductShelf } from "@/components/recommendations/ProductShelf";
import { CoachDrawer } from "@/components/coach/CoachDrawer";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { ProductRecommendation } from "@/types";

const ALL_CIMB_PRODUCTS: ProductRecommendation[] = [
  {
    product_id: "CIMB-UT-001",
    product_name: "CIMB-Principal Asia Dynamic Growth Fund",
    category: "unit_trust",
    risk_level: "Growth",
    min_investment_myr: 1000,
    target_return_pct: 8.5,
    suitability_match_pct: 95,
    suitability_reason:
      "Engineered for high time-horizon profiles seeking Asian market expansion with structured downside rebalancing.",
    description:
      "A flagship equity fund investing across top-tier semiconductor, clean technology, and consumer titans in Greater China, Korea, and ASEAN.",
  },
  {
    product_id: "CIMB-UT-002",
    product_name: "CIMB Islamic Global Sukuk Fund",
    category: "unit_trust",
    risk_level: "Moderate",
    min_investment_myr: 1000,
    target_return_pct: 5.2,
    suitability_match_pct: 91,
    suitability_reason:
      "Provides stable income distribution with low volatility for loss-averse and capital preservation personas.",
    description:
      "Shariah-compliant fixed income portfolio targeting high-grade sovereign and corporate Sukuk issues globally.",
  },
  {
    product_id: "CIMB-PRS-001",
    product_name: "CIMB Islamic PRS Growth Retirement Fund",
    category: "prs",
    risk_level: "Balanced",
    min_investment_myr: 500,
    target_return_pct: 7.0,
    suitability_match_pct: 93,
    suitability_reason:
      "Optimized for disciplined compounders seeking multi-year accumulation with RM 3,000 annual personal tax relief.",
    description:
      "Private Retirement Scheme fund designed to compound long-term retirement wealth with regulated glide-path asset allocation.",
  },
  {
    product_id: "CIMB-FD-001",
    product_name: "CIMB Unfixed Deposit Plus (High-Yield)",
    category: "fixed_deposit",
    risk_level: "Low",
    min_investment_myr: 5000,
    target_return_pct: 3.9,
    suitability_match_pct: 87,
    suitability_reason:
      "Zero capital risk with flexible partial withdrawals without sacrificing accrued interest rates.",
    description:
      "PIDM-protected deposit account offering competitive stepped interest returns with emergency liquidity privileges.",
  },
  {
    product_id: "CIMB-SP-001",
    product_name: "CIMB Global Megatrends Structured Investment",
    category: "structured_product",
    risk_level: "Growth",
    min_investment_myr: 25000,
    target_return_pct: 11.2,
    suitability_match_pct: 89,
    suitability_reason:
      "Tailored for Calculated Strategists and Dynamic Visionaries with high risk appetite seeking enhanced equity participation.",
    description:
      "Structured product offering 90% capital protection with leveraged upside participation in global artificial intelligence and cloud computing leaders.",
  },
  {
    product_id: "CIMB-MM-001",
    product_name: "CIMB Enhanced Cash Fund Plus",
    category: "fixed_deposit",
    risk_level: "Low",
    min_investment_myr: 1000,
    target_return_pct: 3.75,
    suitability_match_pct: 86,
    suitability_reason:
      "Ideal liquid parking vehicle for monthly cash flow buffering and DCA deployment.",
    description:
      "High-liquidity money market fund with daily dividend accruals and T+1 liquidity settlement.",
  },
];

export default function RecommendationsPage() {
  const [isCoachOpen, setIsCoachOpen] = React.useState<boolean>(false);

  return (
    <div className="min-h-[calc(100vh-4rem)] py-12 px-4 sm:px-6 lg:px-8 max-w-6xl mx-auto space-y-10">
      {/* Hero Header */}
      <div className="flex flex-wrap items-center justify-between gap-6 border-b border-white/[0.08] pb-6">
        <div className="space-y-2 max-w-2xl">
          <Badge variant="cimb" size="md">
            CIMB Wealth Marketplace
          </Badge>
          <h1 className="font-display text-3xl sm:text-4xl font-extrabold text-white">
            Institutional Wealth Products
          </h1>
          <p className="text-sm text-slate-300 leading-relaxed">
            Explore our comprehensive suite of Unit Trusts, Shariah-compliant Sukuk, Private Retirement Schemes (PRS), and Structured Investments ranked by FinDNA behavioral compatibility.
          </p>
        </div>

        <Button
          variant="primary"
          size="md"
          onClick={() => setIsCoachOpen(true)}
          className="shadow-cimb-glow shrink-0"
        >
          <Bot className="mr-2 h-4 w-4" />
          <span>Consult AI Coach</span>
        </Button>
      </div>

      {/* Product Shelf Component */}
      <ProductShelf products={ALL_CIMB_PRODUCTS} />

      {/* Slide-over AI Coach Drawer */}
      <CoachDrawer
        isOpen={isCoachOpen}
        onClose={() => setIsCoachOpen(false)}
      />
    </div>
  );
}
