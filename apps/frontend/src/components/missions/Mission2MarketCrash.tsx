"use client";

import * as React from "react";
import { motion } from "framer-motion";
import {
  AlertTriangle,
  ArrowDownRight,
  Flame,
  Radio,
  ShieldCheck,
  TrendingDown,
  TrendingUp,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { useTelemetry } from "@/hooks/useTelemetry";
import { MarketActionRecord, Mission2Payload } from "@/types";
import { formatCurrency, formatPercent } from "@/lib/utils";

interface Mission2MarketCrashProps {
  sessionId: string;
  onComplete: (payload: Mission2Payload) => void;
}

const CRASH_STAGES = [
  { drawdown: 0.0, portfolioVal: 100000, headline: "Market Trading Normal • KLCI Steady at 1,620 pts" },
  { drawdown: -5.0, portfolioVal: 95000, headline: "EARLY DIP: Global semiconductor sector sees surprise profit-taking sell-off." },
  { drawdown: -15.0, portfolioVal: 85000, headline: "BREAKING: Regional supply chain snarls trigger multi-asset liquidation." },
  { drawdown: -22.0, portfolioVal: 78000, headline: "URGENT: Central Banks call emergency liquidity summit as volatility spikes." },
  { drawdown: -31.0, portfolioVal: 69000, headline: "CRASH ALERT: Circuit breakers triggered on Asian tech exchanges. Massive sell orders." },
  { drawdown: -38.0, portfolioVal: 62000, headline: "PEAK PANIC (-38%): Media calls it 'Black Swan Event'. Capitulation across retail accounts." },
];

export function Mission2MarketCrash({ sessionId, onComplete }: Mission2MarketCrashProps) {
  const { getLatencyMs, jitterClicks, logClick, logChoiceSelected } = useTelemetry({
    sessionId,
    missionId: "mission_2",
  });

  const [currentStageIndex, setCurrentStageIndex] = React.useState<number>(0);
  const [actions, setActions] = React.useState<MarketActionRecord[]>([]);
  const [hasPanicSold, setHasPanicSold] = React.useState<boolean>(false);
  const [panicSoldAtPct, setPanicSoldAtPct] = React.useState<number | null>(null);
  const [portfolioVal, setPortfolioVal] = React.useState<number>(100000);
  const [isFinished, setIsFinished] = React.useState<boolean>(false);

  // Crash simulation timer
  React.useEffect(() => {
    if (isFinished) return;

    const timer = setInterval(() => {
      setCurrentStageIndex((prev) => {
        if (prev < CRASH_STAGES.length - 1) {
          const nextIndex = prev + 1;
          const stage = CRASH_STAGES[nextIndex];
          if (!hasPanicSold) {
            setPortfolioVal(stage.portfolioVal);
          }
          return nextIndex;
        } else {
          clearInterval(timer);
          return prev;
        }
      });
    }, 3200);

    return () => clearInterval(timer);
  }, [hasPanicSold, isFinished]);

  const currentStage = CRASH_STAGES[currentStageIndex];

  const handleAction = (actionType: "hold" | "panic_sell" | "buy_dip") => {
    logClick(actionType);
    const latency = getLatencyMs();
    const actionRecord: MarketActionRecord = {
      action_type: actionType,
      drawdown_pct: currentStage.drawdown,
      timestamp_offset_ms: latency,
    };

    logChoiceSelected(actionType, {
      drawdown: currentStage.drawdown,
      portfolioVal,
    });

    const updatedActions = [...actions, actionRecord];
    setActions(updatedActions);

    let finalVal = portfolioVal;

    if (actionType === "panic_sell") {
      setHasPanicSold(true);
      setPanicSoldAtPct(currentStage.drawdown);
      // Freeze value in cash
      finalVal = currentStage.portfolioVal;
    } else if (actionType === "buy_dip") {
      // Deploys cash into discounted assets
      finalVal = portfolioVal + 10000;
      setPortfolioVal(finalVal);
    }

    // If reached peak crash or panic sold or after 3 actions, enable finalize
    if (currentStageIndex >= CRASH_STAGES.length - 1 || actionType === "panic_sell" || updatedActions.length >= 3) {
      setIsFinished(true);
      setTimeout(() => {
        const payload: Mission2Payload = {
          actions: updatedActions,
          final_portfolio_val: finalVal,
          panic_sold_at_pct: actionType === "panic_sell" ? currentStage.drawdown : panicSoldAtPct,
          total_latency_ms: getLatencyMs(),
          jitter_clicks: jitterClicks,
        };
        onComplete(payload);
      }, 800);
    }
  };

  return (
    <div className="space-y-6">
      {/* Live Breaking News Ticker */}
      <div className="flex items-center gap-3 rounded-xl border border-red-500/30 bg-red-950/40 px-4 py-2.5 text-xs text-red-200 shadow-inner">
        <Radio className="h-4 w-4 text-red-400 animate-pulse shrink-0" />
        <span className="font-mono uppercase font-bold text-red-400 shrink-0">MARKET NEWS:</span>
        <motion.p
          key={currentStage.headline}
          initial={{ opacity: 0, y: 6 }}
          animate={{ opacity: 1, y: 0 }}
          className="font-mono truncate"
        >
          {currentStage.headline}
        </motion.p>
      </div>

      {/* Main Simulation Screen */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Market Graph & Live Valuation */}
        <Card variant="elevated" className="lg:col-span-2 p-6 space-y-6 relative overflow-hidden">
          {/* Top Info */}
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <span className="text-xs uppercase tracking-wider font-mono text-slate-400">
                Live Portfolio Valuation
              </span>
              <div className="flex items-baseline gap-3 mt-1">
                <span className="font-display text-4xl font-black text-white">
                  {formatCurrency(portfolioVal)}
                </span>
                <Badge
                  variant={currentStage.drawdown < 0 ? "danger" : "default"}
                  size="md"
                  className="font-mono text-xs"
                >
                  <ArrowDownRight className="mr-1 h-3.5 w-3.5 inline" />
                  {formatPercent(currentStage.drawdown)}
                </Badge>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <span className="h-2.5 w-2.5 rounded-full bg-red-500 animate-ping" />
              <span className="font-mono text-xs text-red-400 font-bold uppercase tracking-wider">
                Live Volatility Shock
              </span>
            </div>
          </div>

          {/* Animated Sparkline / Drawdown Bars */}
          <div className="h-44 w-full rounded-xl bg-slate-950/80 p-4 border border-white/[0.05] flex items-end justify-between gap-2">
            {CRASH_STAGES.map((s, idx) => {
              const isPastOrCurrent = idx <= currentStageIndex;
              const heightPct = Math.max(15, 100 - Math.abs(s.drawdown) * 2.2);
              return (
                <div key={s.drawdown} className="flex-1 flex flex-col items-center gap-2 h-full justify-end">
                  <motion.div
                    initial={{ height: "100%" }}
                    animate={{
                      height: isPastOrCurrent ? `${heightPct}%` : "100%",
                      backgroundColor: isPastOrCurrent
                        ? s.drawdown <= -30
                          ? "#EF4444"
                          : s.drawdown <= -15
                          ? "#F59E0B"
                          : "#38BDF8"
                        : "#334155",
                    }}
                    transition={{ duration: 0.6 }}
                    className="w-full rounded-t-md opacity-80"
                  />
                  <span className="font-mono text-[10px] text-slate-500">
                    {s.drawdown === 0 ? "0%" : `${s.drawdown}%`}
                  </span>
                </div>
              );
            })}
          </div>

          {/* Drawdown Status Alert */}
          {currentStage.drawdown <= -20 && !hasPanicSold && (
            <motion.div
              initial={{ opacity: 0, scale: 0.98 }}
              animate={{ opacity: 1, scale: 1 }}
              className="flex items-center gap-3 rounded-lg border border-red-500/40 bg-red-500/10 p-3 text-xs text-red-300"
            >
              <AlertTriangle className="h-4 w-4 text-red-400 shrink-0 animate-bounce" />
              <span>
                Drawdown exceeds 20%! Emotional stress response active. How do you respond to this plunge?
              </span>
            </motion.div>
          )}

          {hasPanicSold && (
            <div className="flex items-center gap-3 rounded-lg border border-amber-500/40 bg-amber-500/10 p-3 text-xs text-amber-300">
              <ShieldCheck className="h-4 w-4 text-amber-400 shrink-0" />
              <span>
                Positions liquidated to cash at {formatPercent(panicSoldAtPct || 0)} drawdown.
                Portfolio frozen at {formatCurrency(portfolioVal)}.
              </span>
            </div>
          )}
        </Card>

        {/* Action Decision Control Box */}
        <Card variant="default" className="p-6 space-y-4 flex flex-col justify-between">
          <div className="space-y-3">
            <h3 className="font-display text-base font-bold text-slate-100">
              Tactical Crisis Response
            </h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Every second matters in high volatility. Choose your psychological reaction to the market crash:
            </p>
          </div>

          <div className="space-y-3 pt-2">
            {/* Button 1: Panic Sell */}
            <Button
              variant="danger-glow"
              size="lg"
              className="w-full justify-between"
              disabled={hasPanicSold || isFinished}
              onClick={() => handleAction("panic_sell")}
            >
              <span className="flex items-center gap-2">
                <Flame className="h-4 w-4" />
                <span>Panic Sell (100% Cash)</span>
              </span>
              <span className="text-xs opacity-80">Cut Losses</span>
            </Button>

            {/* Button 2: Hold */}
            <Button
              variant="secondary"
              size="lg"
              className="w-full justify-between border-slate-700 hover:border-slate-500"
              disabled={isFinished}
              onClick={() => handleAction("hold")}
            >
              <span className="flex items-center gap-2">
                <ShieldCheck className="h-4 w-4 text-blue-400" />
                <span>Hold Strong</span>
              </span>
              <span className="text-xs text-slate-400">Stay Invested</span>
            </Button>

            {/* Button 3: Buy Dip */}
            <Button
              variant="primary"
              size="lg"
              className="w-full justify-between bg-emerald-600 hover:bg-emerald-500"
              disabled={hasPanicSold || isFinished}
              onClick={() => handleAction("buy_dip")}
            >
              <span className="flex items-center gap-2">
                <TrendingUp className="h-4 w-4 text-emerald-200" />
                <span>Buy the Dip (+RM 10k)</span>
              </span>
              <span className="text-xs text-emerald-200">Deploy Cash</span>
            </Button>
          </div>

          <div className="pt-2 text-center">
            <span className="font-mono text-[11px] text-slate-500">
              Action Count: {actions.length} • Stress Clicks: {jitterClicks}
            </span>
          </div>
        </Card>
      </div>
    </div>
  );
}
