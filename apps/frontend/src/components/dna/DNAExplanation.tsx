"use client";

import * as React from "react";
import {
  Activity,
  AlertCircle,
  Brain,
  CheckCircle2,
  Clock,
  Coins,
  Compass,
  Flame,
  PieChart,
  Shield,
  TrendingUp,
} from "lucide-react";
import { Card } from "@/components/ui/Card";
import { Progress } from "@/components/ui/Progress";
import { PsychometricScores } from "@/types";

interface DNAExplanationProps {
  scores: PsychometricScores;
}

export function DNAExplanation({ scores }: DNAExplanationProps) {
  const dimensions = [
    {
      title: "Risk Appetite",
      score: scores.risk_appetite,
      desc: "Willingness to take calculated capital risk for higher expected compound returns.",
      icon: Flame,
      color: "text-amber-400",
    },
    {
      title: "Loss Aversion",
      score: scores.loss_aversion,
      desc: "Psychological pain sensitivity when experiencing negative portfolio fluctuations.",
      icon: Shield,
      color: "text-blue-400",
    },
    {
      title: "Time Horizon & Patience",
      score: scores.time_horizon,
      desc: "Ability to defer gratification in favor of multi-year compounding cycles.",
      icon: Clock,
      color: "text-cyan-400",
    },
    {
      title: "Emotional Resilience",
      score: scores.emotional_resilience,
      desc: "Composure and discipline under sudden flash crashes and market volatility.",
      icon: Activity,
      color: "text-emerald-400",
    },
    {
      title: "Financial Discipline",
      score: scores.financial_discipline,
      desc: "Adherence to 50/30/20 cash flow budgeting and consistent savings habits.",
      icon: PieChart,
      color: "text-pink-400",
    },
    {
      title: "Market Confidence",
      score: scores.market_confidence,
      desc: "Self-efficacy and decisiveness in seizing undervalued tactical market dip opportunities.",
      icon: TrendingUp,
      color: "text-purple-400",
    },
  ];

  return (
    <Card variant="default" className="p-6 space-y-6">
      <div className="border-b border-white/[0.08] pb-3">
        <h3 className="font-display text-base font-bold text-slate-100">
          6 Psychometric Dimension Breakdown
        </h3>
        <p className="text-xs text-slate-400">
          Individual scores calibrated from sub-second decision telemetry.
        </p>
      </div>

      <div className="space-y-4">
        {dimensions.map((dim) => {
          const Icon = dim.icon;
          return (
            <div
              key={dim.title}
              className="rounded-xl border border-white/[0.06] bg-surface-elevated/70 p-4 space-y-3"
            >
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Icon className={`h-4 w-4 ${dim.color}`} />
                  <span className="text-xs font-bold text-slate-200">{dim.title}</span>
                </div>
                <span className="font-mono text-xs font-bold text-slate-100">
                  {Math.round(dim.score)} / 100
                </span>
              </div>

              <Progress value={dim.score} max={100} variant="cimb" className="h-2" />

              <p className="text-[11px] text-slate-400 leading-relaxed">{dim.desc}</p>
            </div>
          );
        })}
      </div>
    </Card>
  );
}
