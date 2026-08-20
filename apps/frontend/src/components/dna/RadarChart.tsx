"use client";

import * as React from "react";
import {
  PolarAngleAxis,
  PolarGrid,
  PolarRadiusAxis,
  Radar,
  RadarChart as RechartsRadar,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import { PsychometricScores } from "@/types";

interface RadarChartProps {
  scores: PsychometricScores;
  className?: string;
  showBenchmark?: boolean;
}

export function RadarChart({ scores, className, showBenchmark = true }: RadarChartProps) {
  const chartData = [
    {
      dimension: "Risk Appetite",
      userScore: Math.round(scores.risk_appetite),
      benchmark: 48,
      fullMark: 100,
    },
    {
      dimension: "Loss Aversion",
      userScore: Math.round(scores.loss_aversion),
      benchmark: 62,
      fullMark: 100,
    },
    {
      dimension: "Time Horizon",
      userScore: Math.round(scores.time_horizon),
      benchmark: 50,
      fullMark: 100,
    },
    {
      dimension: "Emotional Resilience",
      userScore: Math.round(scores.emotional_resilience),
      benchmark: 52,
      fullMark: 100,
    },
    {
      dimension: "Financial Discipline",
      userScore: Math.round(scores.financial_discipline),
      benchmark: 55,
      fullMark: 100,
    },
    {
      dimension: "Market Confidence",
      userScore: Math.round(scores.market_confidence),
      benchmark: 45,
      fullMark: 100,
    },
  ];

  return (
    <div className={`w-full h-80 sm:h-96 relative ${className ?? ""}`}>
      <ResponsiveContainer width="100%" height="100%">
        <RechartsRadar cx="50%" cy="50%" outerRadius="75%" data={chartData}>
          <PolarGrid
            stroke="rgba(148, 163, 184, 0.2)"
            radialLines={true}
            strokeDasharray="3 3"
          />
          <PolarAngleAxis
            dataKey="dimension"
            tick={{
              fill: "#94A3B8",
              fontSize: 11,
              fontFamily: "var(--font-inter), sans-serif",
              fontWeight: 600,
            }}
          />
          <PolarRadiusAxis
            angle={30}
            domain={[0, 100]}
            tick={{ fill: "#64748B", fontSize: 10 }}
            stroke="rgba(148, 163, 184, 0.15)"
          />

          {showBenchmark && (
            <Radar
              name="National Benchmark"
              dataKey="benchmark"
              stroke="#64748B"
              fill="#64748B"
              fillOpacity={0.15}
              strokeDasharray="4 4"
            />
          )}

          <Radar
            name="Your FinDNA"
            dataKey="userScore"
            stroke="#ED1B24"
            strokeWidth={2.5}
            fill="#ED1B24"
            fillOpacity={0.4}
            dot={{
              r: 4,
              fill: "#ED1B24",
              stroke: "#FFFFFF",
              strokeWidth: 1.5,
            }}
            activeDot={{
              r: 6,
              fill: "#FFFFFF",
              stroke: "#ED1B24",
              strokeWidth: 2,
            }}
          />

          <Tooltip
            contentStyle={{
              backgroundColor: "#182234",
              borderColor: "rgba(255, 255, 255, 0.1)",
              borderRadius: "12px",
              color: "#F8FAFC",
              fontSize: "12px",
              boxShadow: "0 10px 25px -5px rgba(0, 0, 0, 0.5)",
            }}
            formatter={(value: number, name: string) => [`${value} / 100`, name]}
          />
        </RechartsRadar>
      </ResponsiveContainer>

      {/* Legend */}
      <div className="flex items-center justify-center gap-6 mt-2 text-xs font-mono">
        <div className="flex items-center gap-2">
          <span className="h-3 w-3 rounded-full bg-cimb-red shadow-[0_0_8px_rgba(237,27,36,0.6)]" />
          <span className="text-slate-200 font-semibold">Your FinDNA Profile</span>
        </div>
        {showBenchmark && (
          <div className="flex items-center gap-2">
            <span className="h-3 w-3 rounded-full bg-slate-500 border border-dashed border-slate-400" />
            <span className="text-slate-400">Malaysian Benchmark</span>
          </div>
        )}
      </div>
    </div>
  );
}
