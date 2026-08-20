"use client";

import * as React from "react";
import Link from "next/link";
import {
  ArrowRight,
  Brain,
  CheckCircle2,
  Compass,
  LineChart,
  Lock,
  PiggyBank,
  ShieldAlert,
  Sparkles,
  TrendingUp,
  Zap,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";

export default function HomePage() {
  const missions = [
    {
      id: "01",
      title: "Treasure Choice",
      bias: "Prospect Theory & Loss Aversion",
      desc: "Face probabilistic dilemnas in the golden vault. Measure whether you prefer certainty over expected value upside.",
      icon: PiggyBank,
      badge: "Mission 01",
    },
    {
      id: "02",
      title: "Market Crash Simulation",
      bias: "Emotional Resilience & Panic",
      desc: "Watch real-time simulated market drawdowns (-35%). Do you panic sell at the bottom or opportunistically buy the dip?",
      icon: LineChart,
      badge: "Mission 02",
    },
    {
      id: "03",
      title: "Delayed Reward Challenge",
      bias: "Intertemporal Discounting",
      desc: "Interactive yield compounding curve. Test your patience horizon: instant liquidity vs exponential maturity.",
      icon: TrendingUp,
      badge: "Mission 03",
    },
    {
      id: "04",
      title: "Lifestyle & Cash Flow Shock",
      bias: "50/30/20 Budgeting & Buffer",
      desc: "Allocate monthly cash flow and navigate unpredictable real-world emergency liquidity shocks.",
      icon: ShieldAlert,
      badge: "Mission 04",
    },
  ];

  const archetypes = [
    {
      name: "The Calculated Strategist",
      variant: "strategist" as const,
      color: "border-amber-500/40 text-amber-400 bg-amber-500/10",
      desc: "Evaluates risk with probabilistic rigor. High composure during volatility with structured growth bias.",
    },
    {
      name: "The Cautious Preserver",
      variant: "preserver" as const,
      color: "border-blue-500/40 text-blue-400 bg-blue-500/10",
      desc: "Prioritizes capital protection, guaranteed buffers, and defensive yields against market turbulence.",
    },
    {
      name: "The Dynamic Visionary",
      variant: "visionary" as const,
      color: "border-emerald-500/40 text-emerald-400 bg-emerald-500/10",
      desc: "Pursues transformative high-growth horizons and actively deploys liquidity during market dips.",
    },
    {
      name: "The Disciplined Builder",
      variant: "builder" as const,
      color: "border-pink-500/40 text-pink-400 bg-pink-500/10",
      desc: "Methodical compounder driven by strict budgeting rules, regular dollar-cost averaging, and debt avoidance.",
    },
    {
      name: "The Impulsive Opportunist",
      variant: "opportunist" as const,
      color: "border-purple-500/40 text-purple-400 bg-purple-500/10",
      desc: "High sensitivity to market trends and FOMO. Prone to reactive shifts during sudden price action.",
    },
    {
      name: "The Balanced Explorer",
      variant: "explorer" as const,
      color: "border-cyan-500/40 text-cyan-400 bg-cyan-500/10",
      desc: "Adaptive portfolio mindset, blending tactical growth assets with defensive core allocations.",
    },
  ];

  return (
    <div className="flex flex-col min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden py-20 lg:py-28 px-4 sm:px-6 lg:px-8 border-b border-white/[0.08]">
        {/* Glow backdrop blobs */}
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[350px] bg-cimb-red/15 rounded-full blur-[120px] pointer-events-none" />
        <div className="absolute top-1/3 left-1/4 w-[300px] h-[300px] bg-amber-500/10 rounded-full blur-[100px] pointer-events-none" />

        <div className="relative mx-auto max-w-5xl text-center space-y-8">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full border border-cimb-red/30 bg-cimb-red-subtle text-xs font-semibold text-cimb-red tracking-wide animate-pulse">
            <Sparkles className="h-3.5 w-3.5" />
            <span>CIMB Gamified Behavioral Wealth Platform</span>
          </div>

          <h1 className="font-display text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight text-white leading-[1.1]">
            Decode Your True <br />
            <span className="bg-gradient-to-r from-cimb-red via-red-400 to-amber-400 bg-clip-text text-transparent">
              Financial DNA
            </span>
          </h1>

          <p className="mx-auto max-w-2xl text-base sm:text-lg text-slate-300 leading-relaxed font-sans">
            Move beyond static risk questionnaires. FinDNA AI immerses you in real-time interactive
            stress scenarios to reveal your subconscious biases, emotional resilience, and tailored
            CIMB wealth roadmap.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-4">
            <Link href="/assessment">
              <Button size="lg" className="w-full sm:w-auto text-base px-8 py-6 rounded-xl gap-2 font-display">
                Begin Assessment (4 Missions)
                <ArrowRight className="h-5 w-5" />
              </Button>
            </Link>
            <Link href="/archetypes">
              <Button variant="secondary" size="lg" className="w-full sm:w-auto text-base px-8 py-6 rounded-xl gap-2">
                <Compass className="h-5 w-5 text-cimb-red" />
                Explore DNA Archetypes
              </Button>
            </Link>
          </div>

          {/* Value Badges */}
          <div className="pt-8 flex flex-wrap items-center justify-center gap-6 text-xs text-slate-400 font-medium">
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="h-4 w-4 text-emerald-400" /> 6-Axis Behavioral Psychometrics
            </span>
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="h-4 w-4 text-emerald-400" /> Sub-Second Decision Telemetry
            </span>
            <span className="flex items-center gap-1.5">
              <CheckCircle2 className="h-4 w-4 text-emerald-400" /> AI Coach & RM Consultation Briefs
            </span>
          </div>
        </div>
      </section>

      {/* Missions Framework Section */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto w-full space-y-12">
        <div className="text-center space-y-3">
          <Badge variant="cimb" size="md">
            Interactive Protocol
          </Badge>
          <h2 className="font-display text-3xl sm:text-4xl font-bold text-white tracking-tight">
            The 4 Behavioral Assessment Arenas
          </h2>
          <p className="text-sm text-slate-400 max-w-xl mx-auto">
            Each arena measures specific cognitive biases through gamified financial stakes,
            decision timers, and choice architecture.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {missions.map((m) => {
            const Icon = m.icon;
            return (
              <Card key={m.id} interactive className="flex flex-col justify-between">
                <CardHeader className="space-y-3">
                  <div className="flex items-center justify-between">
                    <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-surface-elevated border border-surface-accent text-cimb-red">
                      <Icon className="h-5 w-5" />
                    </div>
                    <Badge variant="default" size="sm" className="font-mono">
                      {m.badge}
                    </Badge>
                  </div>
                  <CardTitle className="text-lg">{m.title}</CardTitle>
                  <p className="text-xs font-semibold text-cimb-red">{m.bias}</p>
                </CardHeader>
                <CardContent>
                  <CardDescription className="text-xs leading-relaxed">{m.desc}</CardDescription>
                </CardContent>
              </Card>
            );
          })}
        </div>
      </section>

      {/* Archetypes Section */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 bg-surface-elevated/40 border-y border-white/[0.06]">
        <div className="max-w-7xl mx-auto space-y-12">
          <div className="text-center space-y-3">
            <Badge variant="default" size="md">
              Psychometric Classification
            </Badge>
            <h2 className="font-display text-3xl sm:text-4xl font-bold text-white tracking-tight">
              6 Distinct Financial DNA Archetypes
            </h2>
            <p className="text-sm text-slate-400 max-w-xl mx-auto">
              Our AI synthesis maps your decision telemetry to one of 6 institutional behavioral
              profiles.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {archetypes.map((arch) => (
              <Card key={arch.name} glass className="space-y-4 p-6">
                <div className="flex items-center justify-between">
                  <Badge variant={arch.variant} size="md">
                    {arch.name}
                  </Badge>
                </div>
                <p className="text-xs text-slate-300 leading-relaxed">{arch.desc}</p>
              </Card>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
