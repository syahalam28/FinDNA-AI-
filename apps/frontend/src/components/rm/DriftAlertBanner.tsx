"use client";

import * as React from "react";
import { AlertTriangle, ArrowRight, ShieldAlert, Sparkles } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { ClientSummary } from "@/types";

interface DriftAlertBannerProps {
  driftClients: ClientSummary[];
  onReviewClient?: (client: ClientSummary) => void;
}

export function DriftAlertBanner({ driftClients, onReviewClient }: DriftAlertBannerProps) {
  if (!driftClients || driftClients.length === 0) return null;

  return (
    <div className="rounded-2xl border border-amber-500/40 bg-gradient-to-r from-amber-500/15 via-surface-card to-surface-card p-5 space-y-3 shadow-lg">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-amber-500/20 text-amber-400 border border-amber-500/30">
            <ShieldAlert className="h-5 w-5 animate-pulse" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h4 className="font-display text-sm font-bold text-amber-300">
                Behavioral Drift Warning Detected ({driftClients.length} Clients)
              </h4>
              <span className="h-2 w-2 rounded-full bg-amber-400 animate-ping" />
            </div>
            <p className="text-xs text-slate-300 mt-0.5">
              Psychometric assessment telemetry indicates changes in loss aversion or panic index exceeding threshold (&gt;15 pts). Immediate portfolio alignment consultation advised.
            </p>
          </div>
        </div>

        {onReviewClient && (
          <Button
            variant="secondary"
            size="sm"
            onClick={() => onReviewClient(driftClients[0])}
            className="border-amber-500/30 text-amber-300 hover:bg-amber-500/20 shrink-0"
          >
            <span>Review Priority Drift</span>
            <ArrowRight className="ml-1.5 h-3.5 w-3.5" />
          </Button>
        )}
      </div>

      <div className="flex flex-wrap gap-2 pt-1 border-t border-amber-500/20">
        {driftClients.slice(0, 4).map((c) => (
          <div
            key={c.user_id}
            className="flex items-center gap-2 rounded-lg bg-surface-elevated/80 px-3 py-1 text-xs border border-white/[0.06] text-slate-300"
          >
            <span className="font-semibold text-white">{c.user_name}</span>
            <span className="font-mono text-amber-400 text-[11px]">
              ({c.drift_summary?.drift_magnitude ?? "+18.4"} pts drift)
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
