"use client";

import * as React from "react";
import {
  CreditCard,
  Lock,
  PieChart,
  ShieldAlert,
  TrendingUp,
  Wallet,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { Slider } from "@/components/ui/Slider";
import { Modal } from "@/components/ui/Modal";
import { useTelemetry } from "@/hooks/useTelemetry";
import { formatCurrency } from "@/lib/utils";
import { Mission4Payload } from "@/types";

interface Mission4LifestyleProps {
  sessionId?: string;
  onComplete: (payload: Mission4Payload) => void | Promise<unknown>;
  isSubmitting?: boolean;
}

const TOTAL_INCOME = 10000; // RM 10,000 monthly household income

export function Mission4Lifestyle({
  sessionId = "",
  onComplete,
  isSubmitting = false,
}: Mission4LifestyleProps) {
  const telemetry = useTelemetry({
    sessionId: sessionId || "local_session",
    missionId: "mission_4",
  });

  // 50/30/20 initial budgeting allocations
  const [needsPct, setNeedsPct] = React.useState<number>(50);
  const [wantsPct, setWantsPct] = React.useState<number>(30);
  const [savingsPct, setSavingsPct] = React.useState<number>(10);
  const [investmentsPct, setInvestmentsPct] = React.useState<number>(10);

  const [budgetConfirmed, setBudgetConfirmed] = React.useState<boolean>(false);
  const [showShockModal, setShowShockModal] = React.useState<boolean>(false);
  const [, setSelectedShockStrategy] = React.useState<string | null>(null);

  const totalPct = needsPct + wantsPct + savingsPct + investmentsPct;
  const isValidTotal = totalPct === 100;

  const handleNeedsChange = (val: number) => {
    telemetry.logSliderAdjust("needs_pct", val);
    setNeedsPct(val);
  };

  const handleWantsChange = (val: number) => {
    telemetry.logSliderAdjust("wants_pct", val);
    setWantsPct(val);
  };

  const handleSavingsChange = (val: number) => {
    telemetry.logSliderAdjust("savings_pct", val);
    setSavingsPct(val);
  };

  const handleInvestmentsChange = (val: number) => {
    telemetry.logSliderAdjust("investments_pct", val);
    setInvestmentsPct(val);
  };

  // Lock budget and trigger emergency shock
  const handleLockBudget = () => {
    if (!isValidTotal) return;
    setBudgetConfirmed(true);
    telemetry.logChoiceSelected("lock_budget", {
      needs_pct: needsPct,
      wants_pct: wantsPct,
      savings_pct: savingsPct,
      investments_pct: investmentsPct,
    });
    setShowShockModal(true);
  };

  // User resolves emergency shock with chosen strategy
  const handleShockStrategy = async (strategy: "emergency_cash" | "credit_card" | "liquidate_investments") => {
    setSelectedShockStrategy(strategy);
    setShowShockModal(false);

    telemetry.logChoiceSelected("shock_strategy", { strategy });

    const payload: Mission4Payload = {
      allocation: {
        needs_pct: needsPct,
        wants_pct: wantsPct,
        savings_pct: savingsPct,
        investments_pct: investmentsPct,
      },
      shock_handling_strategy: strategy,
      remaining_emergency_fund:
        strategy === "emergency_cash"
          ? Math.max(0, TOTAL_INCOME * (savingsPct / 100) - 6000)
          : TOTAL_INCOME * (savingsPct / 100),
      total_latency_ms: telemetry.getLatencyMs(),
    };

    await onComplete(payload);
  };

  return (
    <div className="w-full max-w-4xl mx-auto space-y-8">
      {/* Income Summary Banner */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl bg-surface-elevated/80 border border-white/[0.08] p-5 shadow-lg">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-cimb-red/20 text-cimb-red border border-cimb-red/30">
            <PieChart className="h-6 w-6" />
          </div>
          <div>
            <span className="text-xs font-mono text-slate-400 uppercase tracking-wider">
              Total Monthly Net Cash Flow
            </span>
            <div className="font-display text-2xl font-black text-white">
              {formatCurrency(TOTAL_INCOME)} / month
            </div>
          </div>
        </div>

        <Badge
          variant={isValidTotal ? "success" : "danger"}
          size="md"
          className="font-mono text-xs"
        >
          Sum: {totalPct}%
        </Badge>
      </div>

      {/* Interactive Budget Sliders */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Needs Slider */}
        <Card variant="default" className="p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="h-3 w-3 rounded-full bg-blue-500" />
              <span className="text-sm font-semibold text-slate-200">Essential Needs (50% Rule)</span>
            </div>
            <span className="font-mono text-sm font-bold text-blue-400">
              {needsPct}% • {formatCurrency(TOTAL_INCOME * (needsPct / 100))}
            </span>
          </div>
          <p className="text-xs text-slate-400">
            Rent/Mortgage, groceries, utilities, transport, and insurance.
          </p>
          <Slider
            min={20}
            max={80}
            step={1}
            value={needsPct}
            onChange={handleNeedsChange}
            className="w-full"
          />
        </Card>

        {/* Wants Slider */}
        <Card variant="default" className="p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="h-3 w-3 rounded-full bg-purple-500" />
              <span className="text-sm font-semibold text-slate-200">Lifestyle & Wants (30% Rule)</span>
            </div>
            <span className="font-mono text-sm font-bold text-purple-400">
              {wantsPct}% • {formatCurrency(TOTAL_INCOME * (wantsPct / 100))}
            </span>
          </div>
          <p className="text-xs text-slate-400">
            Dining out, entertainment, holidays, hobbies, and shopping.
          </p>
          <Slider
            min={0}
            max={60}
            step={1}
            value={wantsPct}
            onChange={handleWantsChange}
            className="w-full"
          />
        </Card>

        {/* Emergency Savings Slider */}
        <Card variant="default" className="p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="h-3 w-3 rounded-full bg-emerald-500" />
              <span className="text-sm font-semibold text-slate-200">Emergency Buffer (10%)</span>
            </div>
            <span className="font-mono text-sm font-bold text-emerald-400">
              {savingsPct}% • {formatCurrency(TOTAL_INCOME * (savingsPct / 100))}
            </span>
          </div>
          <p className="text-xs text-slate-400">
            High-yield savings & money market buffers for rainy days.
          </p>
          <Slider
            min={0}
            max={50}
            step={1}
            value={savingsPct}
            onChange={handleSavingsChange}
            className="w-full"
          />
        </Card>

        {/* Wealth Investments Slider */}
        <Card variant="default" className="p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="h-3 w-3 rounded-full bg-amber-500" />
              <span className="text-sm font-semibold text-slate-200">Wealth Investments (10%)</span>
            </div>
            <span className="font-mono text-sm font-bold text-amber-400">
              {investmentsPct}% • {formatCurrency(TOTAL_INCOME * (investmentsPct / 100))}
            </span>
          </div>
          <p className="text-xs text-slate-400">
            CIMB Unit Trusts, PRS retirement, structured funds, and equities.
          </p>
          <Slider
            min={0}
            max={50}
            step={1}
            value={investmentsPct}
            onChange={handleInvestmentsChange}
            className="w-full"
          />
        </Card>
      </div>

      {/* Allocation Stack Bar */}
      <div className="space-y-2">
        <div className="h-4 w-full rounded-full bg-surface-elevated overflow-hidden flex">
          <div style={{ width: `${needsPct}%` }} className="bg-blue-500 transition-all duration-300" />
          <div style={{ width: `${wantsPct}%` }} className="bg-purple-500 transition-all duration-300" />
          <div style={{ width: `${savingsPct}%` }} className="bg-emerald-500 transition-all duration-300" />
          <div style={{ width: `${investmentsPct}%` }} className="bg-amber-500 transition-all duration-300" />
        </div>
      </div>

      {/* Lock Budget Action */}
      <div className="flex justify-end pt-2">
        <Button
          variant="primary"
          size="lg"
          disabled={!isValidTotal || budgetConfirmed || isSubmitting}
          onClick={handleLockBudget}
          className="shadow-cimb-glow"
        >
          <Lock className="mr-2 h-4 w-4" />
          <span>Confirm Budget & Experience Life Shock</span>
        </Button>
      </div>

      {/* Unpredictable Life Emergency Shock Popup Modal */}
      <Modal
        isOpen={showShockModal}
        onClose={() => {}}
        className="max-w-xl"
      >
        <div className="space-y-6">
          {/* Shock Header */}
          <div className="flex items-start gap-4 border-b border-white/[0.08] pb-4">
            <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-status-danger/20 text-status-danger border border-status-danger/30">
              <ShieldAlert className="h-7 w-7 animate-pulse" />
            </div>
            <div className="space-y-1">
              <Badge variant="danger" size="sm">
                CRITICAL LIFE EVENT
              </Badge>
              <h3 className="font-display text-lg font-bold text-white">
                Urgent Hospitalization & Car Transmission Breakdown
              </h3>
              <p className="text-xs text-slate-400">
                A sudden medical and mechanical emergency requires an immediate payment of{" "}
                <span className="font-mono text-status-danger font-bold">RM 6,000</span>.
              </p>
            </div>
          </div>

          {/* Current Buffer State */}
          <div className="rounded-xl bg-surface-elevated/90 p-4 border border-white/[0.06] flex items-center justify-between">
            <span className="text-xs text-slate-300">Your Monthly Savings Allocation:</span>
            <span className="font-mono text-sm font-bold text-emerald-400">
              {formatCurrency(TOTAL_INCOME * (savingsPct / 100))}
            </span>
          </div>

          {/* Strategy Choices */}
          <div className="space-y-3">
            <span className="text-xs font-semibold text-slate-300">
              Select your liquidity absorption strategy:
            </span>

            {/* Option 1: Emergency Cash */}
            <Card
              variant="interactive"
              className="p-4 cursor-pointer hover:border-emerald-500/50 flex items-center justify-between"
              onClick={() => handleShockStrategy("emergency_cash")}
            >
              <div className="flex items-center gap-3">
                <Wallet className="h-5 w-5 text-emerald-400" />
                <div>
                  <h5 className="text-sm font-bold text-slate-100">Use Emergency Cash Reserve</h5>
                  <p className="text-xs text-slate-400">
                    Pay 100% upfront from your rainy day savings buffer.
                  </p>
                </div>
              </div>
              <Badge variant="success" size="sm">Recommended</Badge>
            </Card>

            {/* Option 2: Credit Card */}
            <Card
              variant="interactive"
              className="p-4 cursor-pointer hover:border-amber-500/50 flex items-center justify-between"
              onClick={() => handleShockStrategy("credit_card")}
            >
              <div className="flex items-center gap-3">
                <CreditCard className="h-5 w-5 text-amber-400" />
                <div>
                  <h5 className="text-sm font-bold text-slate-100">Swipe Credit Card & Carry Debt</h5>
                  <p className="text-xs text-slate-400">
                    Preserve cash now, but incur 18% p.a. compounding credit interest.
                  </p>
                </div>
              </div>
              <Badge variant="warning" size="sm">High Interest</Badge>
            </Card>

            {/* Option 3: Liquidate Investments */}
            <Card
              variant="interactive"
              className="p-4 cursor-pointer hover:border-red-500/50 flex items-center justify-between"
              onClick={() => handleShockStrategy("liquidate_investments")}
            >
              <div className="flex items-center gap-3">
                <TrendingUp className="h-5 w-5 text-red-400" />
                <div>
                  <h5 className="text-sm font-bold text-slate-100">Liquidate Long-Term Investments</h5>
                  <p className="text-xs text-slate-400">
                    Forfeit compound growth and trigger potential exit penalties.
                  </p>
                </div>
              </div>
              <Badge variant="danger" size="sm">Forfeit Growth</Badge>
            </Card>
          </div>
        </div>
      </Modal>
    </div>
  );
}
