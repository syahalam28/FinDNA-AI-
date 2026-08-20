"use client";

import * as React from "react";
import Link from "next/link";
import {
  Activity,
  AlertTriangle,
  ArrowRight,
  Brain,
  CheckCircle2,
  Compass,
  Flame,
  Shield,
  Sparkles,
  TrendingUp,
  Zap,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { ARCHETYPE_META, ArchetypeEnum } from "@/types";

const ARCHETYPE_DETAILS = [
  {
    archetype: ArchetypeEnum.CALCULATED_STRATEGIST,
    meta: ARCHETYPE_META[ArchetypeEnum.CALCULATED_STRATEGIST],
    icon: Flame,
    description:
      "Evaluates risks and payoffs using probabilistic expected values. Demonstrates high emotional composure during drawdowns and optimizes entry points.",
    strengths: [
      "Disciplined execution without emotional panic selling",
      "Calculated allocation to high expected-value assets",
      "Rigorous portfolio rebalancing based on fundamental metrics",
    ],
    blindspots: [
      "Over-analyzing market entry timings rather than steady DCA",
      "Reluctance to lock in profits during parabolic macro runs",
    ],
    recommendedMix: "60% Growth Equities • 25% Thematic Megatrends • 15% Money Market",
  },
  {
    archetype: ArchetypeEnum.CAUTIOUS_PRESERVER,
    meta: ARCHETYPE_META[ArchetypeEnum.CAUTIOUS_PRESERVER],
    icon: Shield,
    description:
      "Prioritizes capital protection, guaranteed yields, and downside immunity above speculative returns. High loss aversion score.",
    strengths: [
      "Resilient emergency liquidity reserves",
      "Zero vulnerability to high-risk market speculation or leverage",
      "Reliable cash flow discipline",
    ],
    blindspots: [
      "Inflation drag risk from excess cash hoarding",
      "Hesitation to participate in multi-year equity compounding cycles",
    ],
    recommendedMix: "50% Global Sukuk • 35% Stepped High-Yield Deposits • 15% Conservative Balanced",
  },
  {
    archetype: ArchetypeEnum.DYNAMIC_VISIONARY,
    meta: ARCHETYPE_META[ArchetypeEnum.DYNAMIC_VISIONARY],
    icon: TrendingUp,
    description:
      "High conviction in future mega-trends and transformative industries. Embraces volatility and actively buys during steep market pullbacks.",
    strengths: [
      "Exceptional multi-year compounding patience",
      "Opportunistic buying when markets trade at peak pessimism",
      "Comfort with disruptive thematic investments",
    ],
    blindspots: [
      "Concentration risk in volatile single-sector themes",
      "Underestimating short-term liquidity needs during prolonged recessions",
    ],
    recommendedMix: "70% APAC Dynamic Equities • 20% Global Thematic Sukuk • 10% Cash Reserve",
  },
  {
    archetype: ArchetypeEnum.DISCIPLINED_BUILDER,
    meta: ARCHETYPE_META[ArchetypeEnum.DISCIPLINED_BUILDER],
    icon: Brain,
    description:
      "Methodical and patient wealth accumulator. Sticks strictly to monthly budgeting rules (50/30/20) and automated Dollar-Cost Averaging.",
    strengths: [
      "Consistent recurring savings and investment cadence",
      "Strong emergency shock absorption buffer",
      "High immunity to impulsive market noise",
    ],
    blindspots: [
      "Overly rigid allocation rules when tactical opportunities arise",
      "Reluctance to deploy excess accumulated savings into growth assets",
    ],
    recommendedMix: "40% Core Equity Index • 30% PRS Growth Funds • 30% High-Yield Cash Buffer",
  },
  {
    archetype: ArchetypeEnum.IMPULSIVE_OPPORTUNIST,
    meta: ARCHETYPE_META[ArchetypeEnum.IMPULSIVE_OPPORTUNIST],
    icon: Zap,
    description:
      "High sensitivity to breaking news and market sentiment. Enjoys rapid upside bets but is vulnerable to panic selling and FOMO chasing.",
    strengths: [
      "High agility and willingness to explore novel asset classes",
      "Swift decision-making capability",
      "High enthusiasm for financial market developments",
    ],
    blindspots: [
      "High transaction turnover and emotional trading during volatility",
      "Prone to panic selling near market bottoms",
    ],
    recommendedMix: "40% Structured Capital-Protected Notes • 40% Sukuk Income • 20% Satellite Equities",
  },
  {
    archetype: ArchetypeEnum.BALANCED_EXPLORER,
    meta: ARCHETYPE_META[ArchetypeEnum.BALANCED_EXPLORER],
    icon: Compass,
    description:
      "Well-rounded, pragmatic investor balancing stability and growth. Adapts asset allocation flexibly across economic cycles.",
    strengths: [
      "Holistic diversification across multiple asset classes",
      "Balanced psychological response to market fluctuations",
      "Receptive to licensed financial advisory recommendations",
    ],
    blindspots: [
      "May lack deep conviction in high-growth opportunities",
      "Moderate decision latency when conflicting signals emerge",
    ],
    recommendedMix: "45% Diversified Equities • 35% Sukuk & Fixed Income • 20% Liquid Cash Buffer",
  },
];

export default function ArchetypesPage() {
  return (
    <div className="min-h-[calc(100vh-4rem)] py-12 px-4 sm:px-6 lg:px-8 max-w-6xl mx-auto space-y-12">
      {/* Header */}
      <div className="text-center space-y-4 max-w-3xl mx-auto">
        <Badge variant="cimb" size="md">
          Psychometric Taxonomy
        </Badge>
        <h1 className="font-display text-3xl sm:text-5xl font-extrabold text-white">
          The 6 FinDNA Behavioral Archetypes
        </h1>
        <p className="text-sm sm:text-base text-slate-300 leading-relaxed">
          Our AI behavioral engine maps your micro-telemetry (decision speed, hover switches, panic latency, and liquidity choices) to decode which institutional profile drives your financial decisions.
        </p>

        <div className="pt-2">
          <Link href="/assessment">
            <Button variant="primary" size="lg">
              <Brain className="mr-2 h-4 w-4" />
              Discover Your Archetype in the Arena
            </Button>
          </Link>
        </div>
      </div>

      {/* Archetypes Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {ARCHETYPE_DETAILS.map((detail) => {
          const Icon = detail.icon;
          return (
            <Card
              key={detail.archetype}
              variant="elevated"
              className={`p-6 sm:p-8 space-y-6 ${detail.meta.accent_border} relative overflow-hidden`}
            >
              {/* Top Meta */}
              <div className="flex items-center justify-between border-b border-white/[0.08] pb-4">
                <div className="flex items-center gap-3">
                  <div
                    className="flex h-12 w-12 items-center justify-center rounded-xl"
                    style={{
                      backgroundColor: `${detail.meta.badge_color}20`,
                      color: detail.meta.badge_color,
                      border: `1px solid ${detail.meta.badge_color}40`,
                    }}
                  >
                    <Icon className="h-6 w-6" />
                  </div>
                  <div>
                    <h3 className="font-display text-xl font-bold text-white">
                      {detail.meta.name}
                    </h3>
                    <span className="text-xs font-mono text-slate-400">
                      {detail.meta.risk_tier} Risk Tier
                    </span>
                  </div>
                </div>

                <Badge variant={detail.meta.badge_variant} size="sm">
                  {detail.meta.badge_variant.toUpperCase()}
                </Badge>
              </div>

              {/* Tagline & Narrative */}
              <div className="space-y-2">
                <p className="text-xs text-slate-300 italic">
                  &ldquo;{detail.meta.tagline}&rdquo;
                </p>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  {detail.description}
                </p>
              </div>

              {/* Strengths & Blindspots */}
              <div className="space-y-3 pt-2 text-xs">
                <div className="space-y-1.5">
                  <span className="font-bold uppercase tracking-wider text-emerald-400 block">
                    Core Strengths:
                  </span>
                  <ul className="space-y-1 text-slate-300">
                    {detail.strengths.map((str, i) => (
                      <li key={i} className="flex items-start gap-2">
                        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400 mt-0.5 shrink-0" />
                        <span>{str}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="space-y-1.5 pt-2 border-t border-white/[0.06]">
                  <span className="font-bold uppercase tracking-wider text-amber-400 block">
                    Cognitive Blindspots:
                  </span>
                  <ul className="space-y-1 text-slate-300">
                    {detail.blindspots.map((blind, i) => (
                      <li key={i} className="flex items-start gap-2">
                        <AlertTriangle className="h-3.5 w-3.5 text-amber-400 mt-0.5 shrink-0" />
                        <span>{blind}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>

              {/* Recommended CIMB Allocation */}
              <div className="rounded-xl bg-surface-elevated/80 p-3.5 border border-white/[0.05] space-y-1">
                <span className="text-[10px] font-mono uppercase text-slate-400 block font-semibold">
                  Recommended CIMB Portfolio Structure
                </span>
                <span className="text-xs font-semibold text-white">
                  {detail.recommendedMix}
                </span>
              </div>
            </Card>
          );
        })}
      </div>
    </div>
  );
}
