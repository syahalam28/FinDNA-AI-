"use client";

import * as React from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Brain,
  CheckCircle2,
  Cpu,
  Flame,
  Hourglass,
  Layers,
  PieChart,
  ShieldAlert,
  Sparkles,
  TrendingDown,
  User,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Input } from "@/components/ui/Input";
import { Badge } from "@/components/ui/Badge";
import { MissionHeader } from "./MissionHeader";
import { Mission1Treasure } from "./Mission1Treasure";
import { Mission2MarketCrash } from "./Mission2MarketCrash";
import { Mission3DelayedReward } from "./Mission3DelayedReward";
import { Mission4Lifestyle } from "./Mission4Lifestyle";
import { useAssessment } from "@/hooks/useAssessment";

export function MissionWizard() {
  const {
    sessionId,
    userId,
    userName,
    currentStep,
    isStarting,
    isSubmitting,
    error,
    setUserId,
    setUserName,
    start,
    handleCompleteMission1,
    handleCompleteMission2,
    handleCompleteMission3,
    handleCompleteMission4AndSubmit,
  } = useAssessment();

  const handleStart = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!userId.trim()) return;
    try {
      await start(userId, userName);
    } catch (err) {
      console.warn("Handled start error:", err);
    }
  };

  return (
    <div className="w-full max-w-5xl mx-auto space-y-8">
      {/* =========================================================================
          STEP 0: ONBOARDING & REGISTRATION ARENA
          ========================================================================= */}
      {currentStep === 0 && (
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          className="space-y-8"
        >
          {/* Hero Banner */}
          <div className="relative overflow-hidden rounded-3xl border border-white/[0.08] bg-surface-card p-8 sm:p-12 shadow-elevated">
            <div className="absolute -right-16 -top-16 h-64 w-64 rounded-full bg-cimb-red/10 blur-3xl pointer-events-none" />

            <div className="max-w-2xl space-y-4">
              <div className="inline-flex items-center gap-2 rounded-full border border-cimb-red/30 bg-cimb-red-subtle px-3 py-1 text-xs font-semibold text-cimb-red">
                <Sparkles className="h-3.5 w-3.5" />
                <span>Next-Gen Psychometric Behavioral Profiler</span>
              </div>

              <h1 className="font-display text-3xl sm:text-5xl font-black tracking-tight text-white">
                Discover Your <span className="text-cimb-red">Financial DNA</span>
              </h1>

              <p className="text-sm sm:text-base text-slate-300 leading-relaxed">
                Traditional risk questionnaires fail because people say one thing and do another. FinDNA replaces boring forms with 4 high-stakes gamified behavioral missions that decode your true psychological biases in real time.
              </p>
            </div>

            {/* 4 Mission Cards Overview */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mt-8">
              <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/60 p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <Badge variant="cimb" size="sm">Mission 1</Badge>
                  <Flame className="h-4 w-4 text-amber-400" />
                </div>
                <h4 className="text-xs font-bold text-slate-100">Treasure Choice</h4>
                <p className="text-[11px] text-slate-400">
                  Loss vs gain framing & asymmetric expected value.
                </p>
              </div>

              <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/60 p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <Badge variant="danger" size="sm">Mission 2</Badge>
                  <TrendingDown className="h-4 w-4 text-red-400" />
                </div>
                <h4 className="text-xs font-bold text-slate-100">Market Crash</h4>
                <p className="text-[11px] text-slate-400">
                  Live -38% volatility panic test & emotional resilience.
                </p>
              </div>

              <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/60 p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <Badge variant="info" size="sm">Mission 3</Badge>
                  <Hourglass className="h-4 w-4 text-cyan-400" />
                </div>
                <h4 className="text-xs font-bold text-slate-100">Delayed Reward</h4>
                <p className="text-[11px] text-slate-400">
                  Intertemporal discounting & compounding patience.
                </p>
              </div>

              <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/60 p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <Badge variant="builder" size="sm">Mission 4</Badge>
                  <PieChart className="h-4 w-4 text-pink-400" />
                </div>
                <h4 className="text-xs font-bold text-slate-100">Lifestyle Simulator</h4>
                <p className="text-[11px] text-slate-400">
                  50/30/20 budget architecture & surprise liquidity shock.
                </p>
              </div>
            </div>

            {/* Registration Form */}
            <form onSubmit={handleStart} className="mt-8 pt-6 border-t border-white/[0.08] max-w-xl space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="space-y-1.5">
                  <label className="text-xs font-semibold text-slate-300">Client Name</label>
                  <Input
                    type="text"
                    value={userName}
                    onChange={(e) => setUserName(e.target.value)}
                    placeholder="e.g. Aiman Rahim"
                    required
                  />
                </div>

                <div className="space-y-1.5">
                  <label className="text-xs font-semibold text-slate-300">User / CIMB ID</label>
                  <Input
                    type="text"
                    value={userId}
                    onChange={(e) => setUserId(e.target.value)}
                    placeholder="e.g. user_cimb_8831"
                    required
                  />
                </div>
              </div>

              {error && (
                <div className="flex items-center gap-2 rounded-lg bg-red-500/10 border border-red-500/30 p-3 text-xs text-red-300">
                  <ShieldAlert className="h-4 w-4 text-red-400 shrink-0" />
                  <span>{error}</span>
                </div>
              )}

              <Button
                type="submit"
                variant="primary"
                size="lg"
                className="w-full sm:w-auto"
                isLoading={isStarting}
              >
                <Brain className="mr-2 h-4 w-4" />
                Enter Mission Arena
              </Button>
            </form>
          </div>
        </motion.div>
      )}

      {/* =========================================================================
          MISSION 1: TREASURE CHOICE
          ========================================================================= */}
      {currentStep === 1 && sessionId && (
        <motion.div
          key="step-1"
          initial={{ opacity: 0, scale: 0.98 }}
          animate={{ opacity: 1, scale: 1 }}
          className="space-y-6"
        >
          <MissionHeader
            missionNumber={1}
            title="The Golden Cavern & Obsidian Vault"
            subtitle="Explore how your brain perceives equivalent financial payoffs when presented through gain frames versus loss frames."
            category="Prospect Theory & Loss Aversion"
          />
          <Mission1Treasure sessionId={sessionId} onComplete={handleCompleteMission1} />
        </motion.div>
      )}

      {/* =========================================================================
          MISSION 2: MARKET CRASH SIMULATION
          ========================================================================= */}
      {currentStep === 2 && sessionId && (
        <motion.div
          key="step-2"
          initial={{ opacity: 0, scale: 0.98 }}
          animate={{ opacity: 1, scale: 1 }}
          className="space-y-6"
        >
          <MissionHeader
            missionNumber={2}
            title="Market Crash & Volatility Shock"
            subtitle="A sudden global panic grips the markets. Monitor your real-time emotional composure as your portfolio experiences a steep drawdown."
            category="Emotional Resilience & Panic Index"
          />
          <Mission2MarketCrash sessionId={sessionId} onComplete={handleCompleteMission2} />
        </motion.div>
      )}

      {/* =========================================================================
          MISSION 3: DELAYED REWARD CHALLENGE
          ========================================================================= */}
      {currentStep === 3 && sessionId && (
        <motion.div
          key="step-3"
          initial={{ opacity: 0, scale: 0.98 }}
          animate={{ opacity: 1, scale: 1 }}
          className="space-y-6"
        >
          <MissionHeader
            missionNumber={3}
            title="Compound Patience & Time Horizon"
            subtitle="Measure your personal discount rate by choosing between instant payouts and compounded future returns across multiple time horizons."
            category="Intertemporal Discounting"
          />
          <Mission3DelayedReward sessionId={sessionId} onComplete={handleCompleteMission3} />
        </motion.div>
      )}

      {/* =========================================================================
          MISSION 4: LIFESTYLE SIMULATOR
          ========================================================================= */}
      {currentStep === 4 && sessionId && (
        <motion.div
          key="step-4"
          initial={{ opacity: 0, scale: 0.98 }}
          animate={{ opacity: 1, scale: 1 }}
          className="space-y-6"
        >
          <MissionHeader
            missionNumber={4}
            title="50/30/20 Lifestyle & Emergency Shock"
            subtitle="Design your ideal monthly cash flow allocation across needs, wants, savings, and investments, then survive a sudden unexpected liquidity shock."
            category="Financial Discipline & Buffer Strength"
          />
          <Mission4Lifestyle
            sessionId={sessionId}
            onComplete={handleCompleteMission4AndSubmit}
            isSubmitting={isSubmitting}
          />
        </motion.div>
      )}

      {/* =========================================================================
          STEP 5: SUBMITTING / AI AGENT PIPELINE RUNNING
          ========================================================================= */}
      {currentStep === 5 && (
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="rounded-3xl border border-cimb-red/30 bg-surface-card p-12 text-center space-y-6 max-w-xl mx-auto shadow-elevated"
        >
          <div className="relative mx-auto flex h-24 w-24 items-center justify-center rounded-2xl bg-cimb-red/20 text-cimb-red border border-cimb-red/40 pulse-ring">
            <Cpu className="h-10 w-10 animate-pulse text-cimb-red" />
          </div>

          <div className="space-y-2">
            <h2 className="font-display text-2xl font-bold text-white">
              Synthesizing Your Financial DNA
            </h2>
            <p className="text-xs text-slate-400 max-w-md mx-auto leading-relaxed">
              Our 5 AI Multi-Agent pipeline (Observer, Analyzer, DNA Profiler, Product Matcher, and Coach) is analyzing your micro-telemetry and behavioral choices...
            </p>
          </div>

          <div className="flex flex-col gap-2 pt-2 text-xs font-mono text-slate-400">
            <div className="flex items-center justify-between px-4 py-2 rounded-lg bg-surface-elevated border border-white/[0.05]">
              <span className="flex items-center gap-2">
                <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                <span>Micro-Telemetry Latency Decoded</span>
              </span>
              <span className="text-emerald-400">100%</span>
            </div>
            <div className="flex items-center justify-between px-4 py-2 rounded-lg bg-surface-elevated border border-white/[0.05]">
              <span className="flex items-center gap-2">
                <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                <span>Psychometric Radar Calibration</span>
              </span>
              <span className="text-emerald-400">100%</span>
            </div>
            <div className="flex items-center justify-between px-4 py-2 rounded-lg bg-surface-elevated border border-white/[0.05]">
              <span className="flex items-center gap-2">
                <Layers className="h-4 w-4 text-cimb-red animate-spin" />
                <span>CIMB Wealth Product Suitability Matching</span>
              </span>
              <span className="text-cimb-red">Processing...</span>
            </div>
          </div>
        </motion.div>
      )}
    </div>
  );
}
