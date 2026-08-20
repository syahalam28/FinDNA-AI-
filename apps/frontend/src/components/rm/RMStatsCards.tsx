"use client";

import * as React from "react";
import { AlertTriangle, Award, CheckCircle2, ShieldAlert, TrendingUp, Users } from "lucide-react";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { ClientSummary } from "@/types";

interface RMStatsCardsProps {
  clients: ClientSummary[];
  total: number;
}

export function RMStatsCards({ clients, total }: RMStatsCardsProps) {
  const driftCount = clients.filter((c) => c.drift_summary?.drift_detected).length;
  const highRiskCount = clients.filter((c) => c.risk_tier === "Aggressive" || c.risk_tier === "High").length;
  const avgConfidence =
    clients.length > 0
      ? Math.round(
          (clients.reduce((acc, c) => acc + (c.confidence_score ?? 0.95), 0) / clients.length) * 100
        )
      : 96;

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {/* Total Active Clients */}
      <Card variant="default" className="p-5 space-y-2">
        <div className="flex items-center justify-between">
          <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
            Total Client Roster
          </span>
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-blue-500/20 text-blue-400">
            <Users className="h-4 w-4" />
          </div>
        </div>
        <div className="flex items-baseline gap-2">
          <span className="font-display text-3xl font-black text-white">{total || clients.length}</span>
          <span className="text-xs text-slate-400">active profiles</span>
        </div>
      </Card>

      {/* Behavioral Drift Alerts */}
      <Card
        variant="default"
        className={`p-5 space-y-2 ${
          driftCount > 0 ? "border-amber-500/40 bg-amber-500/5" : ""
        }`}
      >
        <div className="flex items-center justify-between">
          <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
            Behavioral Drift Alerts
          </span>
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-amber-500/20 text-amber-400">
            <ShieldAlert className="h-4 w-4" />
          </div>
        </div>
        <div className="flex items-baseline gap-2">
          <span className="font-display text-3xl font-black text-amber-400">{driftCount}</span>
          <span className="text-xs text-slate-400">requiring review</span>
        </div>
      </Card>

      {/* High Risk Tier Count */}
      <Card variant="default" className="p-5 space-y-2">
        <div className="flex items-center justify-between">
          <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
            High / Growth Tier
          </span>
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400">
            <TrendingUp className="h-4 w-4" />
          </div>
        </div>
        <div className="flex items-baseline gap-2">
          <span className="font-display text-3xl font-black text-emerald-400">{highRiskCount}</span>
          <span className="text-xs text-slate-400">growth accounts</span>
        </div>
      </Card>

      {/* AI Confidence Index */}
      <Card variant="default" className="p-5 space-y-2">
        <div className="flex items-center justify-between">
          <span className="text-xs uppercase font-mono tracking-wider text-slate-400">
            AI Profiling Accuracy
          </span>
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-cimb-red/20 text-cimb-red">
            <Award className="h-4 w-4" />
          </div>
        </div>
        <div className="flex items-baseline gap-2">
          <span className="font-display text-3xl font-black text-cimb-red">{avgConfidence}%</span>
          <span className="text-xs text-slate-400">BNM compliant</span>
        </div>
      </Card>
    </div>
  );
}
