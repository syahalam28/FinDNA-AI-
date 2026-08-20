"use client";

import * as React from "react";
import {
  AlertTriangle,
  Brain,
  CheckCircle2,
  Compass,
  Flame,
  Shield,
  Sparkles,
  TrendingUp,
  Zap,
} from "lucide-react";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { FinancialDNAResult } from "@/types";
import { getArchetypeMeta } from "@/lib/utils";

interface ArchetypeCardProps {
  dna: FinancialDNAResult;
}

export function ArchetypeCard({ dna }: ArchetypeCardProps) {
  const meta = getArchetypeMeta(dna.archetype);

  const getArchetypeIcon = () => {
    switch (meta.id) {
      case "the_calculated_strategist":
        return Flame;
      case "the_cautious_preserver":
        return Shield;
      case "the_dynamic_visionary":
        return TrendingUp;
      case "the_disciplined_builder":
        return Brain;
      case "the_impulsive_opportunist":
        return Zap;
      case "the_balanced_explorer":
      default:
        return Compass;
    }
  };

  const Icon = getArchetypeIcon();

  return (
    <Card variant="elevated" className={`p-6 sm:p-8 space-y-6 relative overflow-hidden ${meta.accent_border}`}>
      {/* Background Ambient Glow */}
      <div
        className="absolute -right-24 -top-24 h-64 w-64 rounded-full blur-3xl pointer-events-none opacity-40"
        style={{ backgroundColor: meta.badge_color }}
      />

      {/* Header Banner */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-6">
        <div className="flex items-center gap-4">
          <div
            className="flex h-16 w-16 items-center justify-center rounded-2xl shadow-lg"
            style={{
              backgroundColor: `${meta.badge_color}25`,
              color: meta.badge_color,
              border: `1px solid ${meta.badge_color}50`,
            }}
          >
            <Icon className="h-8 w-8" />
          </div>

          <div className="space-y-1">
            <div className="flex items-center gap-2.5">
              <span className="font-mono text-xs uppercase tracking-wider text-slate-400">
                Financial Persona Archetype
              </span>
              <Badge variant="cimb" size="sm">
                {dna.suitability_risk_tier} Tier
              </Badge>
            </div>
            <h2 className="font-display text-2xl sm:text-3xl font-black text-white">
              {dna.archetype}
            </h2>
            <p className="text-xs sm:text-sm text-slate-300 italic">
              &ldquo;{dna.archetype_tagline}&rdquo;
            </p>
          </div>
        </div>

        <div className="flex flex-col items-end gap-1">
          <span className="text-[11px] font-mono text-slate-400">Assessment ID</span>
          <span className="text-xs font-mono font-semibold text-slate-200">
            {dna.session_id.slice(0, 13)}...
          </span>
        </div>
      </div>

      {/* Narrative AI Summary */}
      <div className="space-y-2 rounded-xl bg-surface-elevated/70 p-4 border border-white/[0.05]">
        <div className="flex items-center gap-2 text-xs font-bold text-slate-200">
          <Sparkles className="h-4 w-4 text-cimb-red" />
          <span>AI Behavioral Synthesis</span>
        </div>
        <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
          {dna.dna_summary}
        </p>
      </div>

      {/* Strengths and Blindspots Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-2">
        {/* Strengths */}
        <div className="space-y-3 rounded-xl border border-emerald-500/20 bg-emerald-500/5 p-4">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-emerald-400">
            <CheckCircle2 className="h-4 w-4" />
            <span>Key Behavioral Strengths</span>
          </div>
          <ul className="space-y-2 text-xs text-slate-300">
            {dna.key_strengths.map((str, idx) => (
              <li key={idx} className="flex items-start gap-2">
                <span className="h-1.5 w-1.5 rounded-full bg-emerald-400 mt-1.5 shrink-0" />
                <span>{str}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Blindspots */}
        <div className="space-y-3 rounded-xl border border-amber-500/20 bg-amber-500/5 p-4">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-400">
            <AlertTriangle className="h-4 w-4" />
            <span>Cognitive Blindspots to Watch</span>
          </div>
          <ul className="space-y-2 text-xs text-slate-300">
            {dna.potential_blindspots.map((blind, idx) => (
              <li key={idx} className="flex items-start gap-2">
                <span className="h-1.5 w-1.5 rounded-full bg-amber-400 mt-1.5 shrink-0" />
                <span>{blind}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      {/* Cognitive Biases Detected */}
      {dna.radar_scores.cognitive_biases && dna.radar_scores.cognitive_biases.length > 0 && (
        <div className="pt-2 border-t border-white/[0.08] flex flex-wrap items-center gap-2">
          <span className="text-xs font-mono text-slate-400 mr-2">Biases Detected:</span>
          {dna.radar_scores.cognitive_biases.map((bias) => (
            <Badge key={bias} variant="warning" size="sm">
              {bias.replace(/_/g, " ")}
            </Badge>
          ))}
        </div>
      )}
    </Card>
  );
}
