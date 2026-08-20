"use client";

import * as React from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Calendar, Clock, DollarSign, Gem, Hourglass, Sparkles } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { useTelemetry } from "@/hooks/useTelemetry";
import { DelayedChoiceRecord, Mission3Payload } from "@/types";
import { formatCurrency } from "@/lib/utils";

interface Mission3DelayedRewardProps {
  sessionId: string;
  onComplete: (payload: Mission3Payload) => void;
}

const DELAY_HORIZONS = [
  { delayMonths: 1, presentVal: 1000, futureVal: 1100, label: "1 Month Horizon (+10%)" },
  { delayMonths: 6, presentVal: 1000, futureVal: 1350, label: "6 Months Horizon (+35%)" },
  { delayMonths: 12, presentVal: 1000, futureVal: 2000, label: "12 Months Horizon (+100%)" },
  { delayMonths: 60, presentVal: 1000, futureVal: 7000, label: "5 Years Horizon (+600%)" },
];

export function Mission3DelayedReward({ sessionId, onComplete }: Mission3DelayedRewardProps) {
  const { getLatencyMs, logClick, logChoiceSelected } = useTelemetry({
    sessionId,
    missionId: "mission_3",
  });

  const [currentIndex, setCurrentIndex] = React.useState<number>(0);
  const [choices, setChoices] = React.useState<DelayedChoiceRecord[]>([]);

  const currentHorizon = DELAY_HORIZONS[currentIndex];

  const handleSelectChoice = (option: "instant" | "delayed") => {
    logClick(option);
    logChoiceSelected(option, {
      delayMonths: currentHorizon.delayMonths,
      presentVal: currentHorizon.presentVal,
      futureVal: currentHorizon.futureVal,
    });

    const choiceRecord: DelayedChoiceRecord = {
      delay_months: currentHorizon.delayMonths,
      present_val: currentHorizon.presentVal,
      future_val: currentHorizon.futureVal,
      chosen_option: option,
    };

    const updatedChoices = [...choices, choiceRecord];
    setChoices(updatedChoices);

    if (currentIndex < DELAY_HORIZONS.length - 1) {
      setCurrentIndex((prev) => prev + 1);
    } else {
      // Finalize Mission 3
      setTimeout(() => {
        const payload: Mission3Payload = {
          choices: updatedChoices,
          total_dwell_time_ms: getLatencyMs(),
        };
        onComplete(payload);
      }, 400);
    }
  };

  return (
    <div className="space-y-6">
      {/* Horizon Progress Breadcrumbs */}
      <div className="flex items-center justify-between rounded-xl border border-white/[0.08] bg-surface-card p-4">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-cyan-500/20 text-cyan-400">
            <Hourglass className="h-5 w-5 animate-spin-slow" />
          </div>
          <div>
            <h3 className="font-display text-sm font-bold text-slate-100">
              Intertemporal Valuation Challenge ({currentIndex + 1} of {DELAY_HORIZONS.length})
            </h3>
            <p className="text-xs text-slate-400">
              Would you rather take cash right now, or wait for compound rewards?
            </p>
          </div>
        </div>

        <div className="flex items-center gap-1.5">
          {DELAY_HORIZONS.map((h, i) => (
            <div
              key={h.delayMonths}
              className={`h-2.5 w-7 rounded-full transition-colors ${
                i === currentIndex
                  ? "bg-cyan-400 shadow-[0_0_8px_rgba(6,182,212,0.6)]"
                  : i < currentIndex
                  ? "bg-emerald-500"
                  : "bg-surface-accent"
              }`}
            />
          ))}
        </div>
      </div>

      <AnimatePresence mode="wait">
        <motion.div
          key={currentHorizon.delayMonths}
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -16 }}
          transition={{ duration: 0.35 }}
          className="grid grid-cols-1 md:grid-cols-2 gap-6"
        >
          {/* Option A: Instant Payout */}
          <Card
            variant="interactive"
            className="p-8 space-y-6 text-center group cursor-pointer hover:border-cyan-500/50"
            onClick={() => handleSelectChoice("instant")}
          >
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface-elevated text-xs font-mono text-slate-400 border border-white/[0.06]">
              <Clock className="h-3.5 w-3.5 text-slate-400" />
              <span>Instant Gratification</span>
            </div>

            <div className="space-y-2">
              <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
                Payout Right Now
              </span>
              <div className="font-display text-4xl font-black text-white group-hover:text-cyan-300 transition-colors">
                {formatCurrency(currentHorizon.presentVal)}
              </div>
              <p className="text-xs text-slate-400">
                Transferred to your CIMB account today. Zero waiting required.
              </p>
            </div>

            <Button variant="secondary" size="lg" className="w-full">
              <DollarSign className="mr-2 h-4 w-4" />
              Claim {formatCurrency(currentHorizon.presentVal)} Today
            </Button>
          </Card>

          {/* Option B: Delayed Compound Reward */}
          <Card
            variant="cimb"
            className="p-8 space-y-6 text-center group cursor-pointer hover:border-cimb-red"
            onClick={() => handleSelectChoice("delayed")}
          >
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cimb-red-subtle text-xs font-mono text-cimb-red border border-cimb-red/30">
              <Sparkles className="h-3.5 w-3.5 text-cimb-red" />
              <span>{currentHorizon.label}</span>
            </div>

            <div className="space-y-2">
              <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
                Future Compounded Value
              </span>
              <div className="font-display text-4xl font-black text-emerald-400 group-hover:scale-105 transition-transform">
                {formatCurrency(currentHorizon.futureVal)}
              </div>
              <p className="text-xs text-slate-300">
                Wait {currentHorizon.delayMonths} {currentHorizon.delayMonths === 1 ? "month" : "months"} to harvest a{" "}
                <strong className="text-emerald-400">
                  +{formatCurrency(currentHorizon.futureVal - currentHorizon.presentVal)}
                </strong>{" "}
                patience premium.
              </p>
            </div>

            <Button variant="primary" size="lg" className="w-full">
              <Calendar className="mr-2 h-4 w-4" />
              Wait {currentHorizon.delayMonths}M for {formatCurrency(currentHorizon.futureVal)}
            </Button>
          </Card>
        </motion.div>
      </AnimatePresence>
    </div>
  );
}
