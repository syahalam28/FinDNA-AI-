"use client";

import * as React from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Coins, Flame, Gem, HelpCircle, Shield, TrendingUp, Zap } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { useTelemetry } from "@/hooks/useTelemetry";
import { Mission1Payload } from "@/types";
import { formatCurrency } from "@/lib/utils";

interface Mission1TreasureProps {
  sessionId: string;
  onComplete: (payload: Mission1Payload) => void;
}

export function Mission1Treasure({ sessionId, onComplete }: Mission1TreasureProps) {
  const { getLatencyMs, hoverSwitches, logHoverSwitch, logClick, logChoiceSelected } = useTelemetry({
    sessionId,
    missionId: "mission_1",
  });

  const [currentRound, setCurrentRound] = React.useState<1 | 2 | 3>(1);
  const [round1Choice, setRound1Choice] = React.useState<string | null>(null);
  const [round2Choice, setRound2Choice] = React.useState<string | null>(null);
  const [acceptedRatios, setAcceptedRatios] = React.useState<number[]>([]);

  // Round 3 Asymmetric bets state
  const asymmetricBets = [
    { ratio: 1.25, win: 1250, lose: 1000, label: "Conservative Asymmetry (1.25x)" },
    { ratio: 2.0, win: 2000, lose: 1000, label: "Balanced Double-Up (2.0x)" },
    { ratio: 3.75, win: 3750, lose: 1000, label: "Aggressive Multiplier (3.75x)" },
  ];
  const [currentBetIndex, setCurrentBetIndex] = React.useState<number>(0);

  const handleRound1Select = (choice: "option_a_guaranteed" | "option_b_gamble") => {
    logClick(choice);
    logChoiceSelected(choice, { round: 1 });
    setRound1Choice(choice);
    setTimeout(() => {
      setCurrentRound(2);
    }, 450);
  };

  const handleRound2Select = (choice: "option_a_guaranteed_loss" | "option_b_gamble_loss") => {
    logClick(choice);
    logChoiceSelected(choice, { round: 2 });
    setRound2Choice(choice);
    setTimeout(() => {
      setCurrentRound(3);
    }, 450);
  };

  const handleBetDecision = (accept: boolean) => {
    const bet = asymmetricBets[currentBetIndex];
    logClick(accept ? "accept_bet" : "reject_bet");
    logChoiceSelected(accept ? "accept" : "reject", {
      round: 3,
      ratio: bet.ratio,
    });

    const updated = accept ? [...acceptedRatios, bet.ratio] : acceptedRatios;
    if (accept) {
      setAcceptedRatios(updated);
    }

    if (currentBetIndex < asymmetricBets.length - 1) {
      setCurrentBetIndex((prev) => prev + 1);
    } else {
      // Finalize Mission 1
      const payload: Mission1Payload = {
        round_1_choice: round1Choice || "option_a_guaranteed",
        round_2_choice: round2Choice || "option_a_guaranteed_loss",
        round_3_accepted_ratios: updated,
        total_latency_ms: getLatencyMs(),
        hover_switches: hoverSwitches,
      };
      onComplete(payload);
    }
  };

  return (
    <div className="space-y-6">
      <AnimatePresence mode="wait">
        {/* =========================================================================
            ROUND 1: GAIN FRAME (PROSPECT THEORY)
            ========================================================================= */}
        {currentRound === 1 && (
          <motion.div
            key="round-1"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            transition={{ duration: 0.3 }}
            className="space-y-6"
          >
            <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-4 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-amber-500/20 text-amber-400">
                  <Coins className="h-5 w-5" />
                </div>
                <div>
                  <h3 className="font-display text-sm font-bold text-amber-300">
                    Round 1 of 3: The Golden Cavern Dilemma
                  </h3>
                  <p className="text-xs text-slate-400">
                    You have discovered an ancient treasure vault. Choose your extraction strategy:
                  </p>
                </div>
              </div>
              <Badge variant="warning" size="sm">Gain Frame</Badge>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Option A: Guaranteed */}
              <Card
                variant={round1Choice === "option_a_guaranteed" ? "cimb" : "interactive"}
                className="p-6 cursor-pointer space-y-4 transition-all hover:border-cimb-red/50 relative overflow-hidden group"
                onClick={() => handleRound1Select("option_a_guaranteed")}
                onMouseEnter={() => logHoverSwitch(round1Choice || undefined, "option_a_guaranteed")}
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs text-slate-400 uppercase tracking-wider">
                    Strategy A
                  </span>
                  <Badge variant="success" size="sm">100% Guaranteed</Badge>
                </div>
                <div className="space-y-1">
                  <div className="font-display text-3xl font-black text-emerald-400">
                    +{formatCurrency(1000)}
                  </div>
                  <p className="text-xs text-slate-300">
                    Walk away immediately with guaranteed gold. Zero downside risk.
                  </p>
                </div>
                <div className="pt-2 flex items-center gap-2 text-xs text-slate-400 group-hover:text-white">
                  <Shield className="h-4 w-4 text-emerald-400" />
                  <span>Certain Payout • 0% Volatility</span>
                </div>
              </Card>

              {/* Option B: Gamble */}
              <Card
                variant={round1Choice === "option_b_gamble" ? "cimb" : "interactive"}
                className="p-6 cursor-pointer space-y-4 transition-all hover:border-cimb-red/50 relative overflow-hidden group"
                onClick={() => handleRound1Select("option_b_gamble")}
                onMouseEnter={() => logHoverSwitch(round1Choice || undefined, "option_b_gamble")}
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs text-slate-400 uppercase tracking-wider">
                    Strategy B
                  </span>
                  <Badge variant="warning" size="sm">50 / 50 Gamble</Badge>
                </div>
                <div className="space-y-1">
                  <div className="font-display text-3xl font-black text-amber-400">
                    +{formatCurrency(2500)}{" "}
                    <span className="text-sm font-normal text-slate-400">or</span>{" "}
                    {formatCurrency(0)}
                  </div>
                  <p className="text-xs text-slate-300">
                    50% chance of a massive windfall, but 50% chance of walking away empty-handed.
                  </p>
                </div>
                <div className="pt-2 flex items-center gap-2 text-xs text-slate-400 group-hover:text-white">
                  <TrendingUp className="h-4 w-4 text-amber-400" />
                  <span>Expected Value: {formatCurrency(1250)}</span>
                </div>
              </Card>
            </div>
          </motion.div>
        )}

        {/* =========================================================================
            ROUND 2: LOSS FRAME (PROSPECT THEORY)
            ========================================================================= */}
        {currentRound === 2 && (
          <motion.div
            key="round-2"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            transition={{ duration: 0.3 }}
            className="space-y-6"
          >
            <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-4 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-red-500/20 text-red-400">
                  <Flame className="h-5 w-5" />
                </div>
                <div>
                  <h3 className="font-display text-sm font-bold text-red-300">
                    Round 2 of 3: The Obsidian Vault Penalty
                  </h3>
                  <p className="text-xs text-slate-400">
                    The temple begins to collapse! A tax penalty must be paid. Choose your loss mitigation:
                  </p>
                </div>
              </div>
              <Badge variant="danger" size="sm">Loss Frame</Badge>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Option A: Guaranteed Loss */}
              <Card
                variant={round2Choice === "option_a_guaranteed_loss" ? "cimb" : "interactive"}
                className="p-6 cursor-pointer space-y-4 transition-all hover:border-red-500/50 relative overflow-hidden group"
                onClick={() => handleRound2Select("option_a_guaranteed_loss")}
                onMouseEnter={() => logHoverSwitch(round2Choice || undefined, "option_a_guaranteed_loss")}
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs text-slate-400 uppercase tracking-wider">
                    Defense A
                  </span>
                  <Badge variant="danger" size="sm">Certain Penalty</Badge>
                </div>
                <div className="space-y-1">
                  <div className="font-display text-3xl font-black text-red-400">
                    -{formatCurrency(400)}
                  </div>
                  <p className="text-xs text-slate-300">
                    Absorb a fixed, certain penalty of RM 400. Prevent catastrophic ruin.
                  </p>
                </div>
                <div className="pt-2 flex items-center gap-2 text-xs text-slate-400 group-hover:text-white">
                  <Shield className="h-4 w-4 text-red-400" />
                  <span>Deterministic Outcome • Fixed Cost</span>
                </div>
              </Card>

              {/* Option B: Gamble Loss */}
              <Card
                variant={round2Choice === "option_b_gamble_loss" ? "cimb" : "interactive"}
                className="p-6 cursor-pointer space-y-4 transition-all hover:border-red-500/50 relative overflow-hidden group"
                onClick={() => handleRound2Select("option_b_gamble_loss")}
                onMouseEnter={() => logHoverSwitch(round2Choice || undefined, "option_b_gamble_loss")}
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs text-slate-400 uppercase tracking-wider">
                    Defense B
                  </span>
                  <Badge variant="warning" size="sm">50 / 50 Risk</Badge>
                </div>
                <div className="space-y-1">
                  <div className="font-display text-3xl font-black text-amber-400">
                    -{formatCurrency(1000)}{" "}
                    <span className="text-sm font-normal text-slate-400">or</span>{" "}
                    {formatCurrency(0)}
                  </div>
                  <p className="text-xs text-slate-300">
                    50% chance of escaping with 0 penalty, but 50% chance of losing RM 1,000.
                  </p>
                </div>
                <div className="pt-2 flex items-center gap-2 text-xs text-slate-400 group-hover:text-white">
                  <HelpCircle className="h-4 w-4 text-amber-400" />
                  <span>Expected Value: -{formatCurrency(500)}</span>
                </div>
              </Card>
            </div>
          </motion.div>
        )}

        {/* =========================================================================
            ROUND 3: ASYMMETRIC GAMBLE MULTIPLIERS
            ========================================================================= */}
        {currentRound === 3 && (
          <motion.div
            key="round-3"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            transition={{ duration: 0.3 }}
            className="space-y-6"
          >
            <div className="rounded-xl border border-purple-500/20 bg-purple-500/5 p-4 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-purple-500/20 text-purple-400">
                  <Zap className="h-5 w-5" />
                </div>
                <div>
                  <h3 className="font-display text-sm font-bold text-purple-300">
                    Round 3 of 3: Asymmetric Coin Flip Challenge ({currentBetIndex + 1}/
                    {asymmetricBets.length})
                  </h3>
                  <p className="text-xs text-slate-400">
                    A coin is tossed. If Heads you win, if Tails you lose. Will you take this bet?
                  </p>
                </div>
              </div>
              <Badge variant="opportunist" size="sm">
                Multiplier {asymmetricBets[currentBetIndex].ratio}x
              </Badge>
            </div>

            {/* Asymmetric Bet Card */}
            <Card variant="elevated" className="p-8 text-center space-y-6 relative overflow-hidden">
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface-elevated text-xs font-mono text-slate-300 border border-white/[0.08]">
                <Gem className="h-3.5 w-3.5 text-purple-400" />
                <span>{asymmetricBets[currentBetIndex].label}</span>
              </div>

              <div className="grid grid-cols-2 gap-6 max-w-md mx-auto">
                <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 p-4 space-y-1">
                  <span className="text-[11px] uppercase tracking-wider font-semibold text-emerald-400">
                    Heads (50%)
                  </span>
                  <div className="font-display text-2xl sm:text-3xl font-black text-emerald-300">
                    +{formatCurrency(asymmetricBets[currentBetIndex].win)}
                  </div>
                </div>

                <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-4 space-y-1">
                  <span className="text-[11px] uppercase tracking-wider font-semibold text-red-400">
                    Tails (50%)
                  </span>
                  <div className="font-display text-2xl sm:text-3xl font-black text-red-300">
                    -{formatCurrency(asymmetricBets[currentBetIndex].lose)}
                  </div>
                </div>
              </div>

              <div className="flex items-center justify-center gap-4 pt-4">
                <Button
                  variant="secondary"
                  size="lg"
                  className="w-40 border-slate-700"
                  onClick={() => handleBetDecision(false)}
                >
                  Decline Bet
                </Button>
                <Button
                  variant="primary"
                  size="lg"
                  className="w-40"
                  onClick={() => handleBetDecision(true)}
                >
                  Accept Bet
                </Button>
              </div>
            </Card>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
