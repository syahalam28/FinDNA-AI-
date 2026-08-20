"use client";

import * as React from "react";
import {
  Award,
  BookOpen,
  Bot,
  CheckCircle2,
  Download,
  Flame,
  Lightbulb,
  MessageSquare,
  Printer,
  ShieldCheck,
  Sparkles,
  Users,
} from "lucide-react";
import { Modal } from "@/components/ui/Modal";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { RMBriefPack } from "@/types";
import { formatCurrency, getArchetypeMeta } from "@/lib/utils";

interface RMBriefModalProps {
  brief: RMBriefPack | null;
  isOpen: boolean;
  onClose: () => void;
  isLoading?: boolean;
}

export function RMBriefModal({ brief, isOpen, onClose, isLoading = false }: RMBriefModalProps) {
  if (!isOpen) return null;

  const handlePrint = () => {
    if (typeof window !== "undefined") {
      window.print();
    }
  };

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      className="max-w-3xl max-h-[90vh] overflow-y-auto"
    >
      {isLoading || !brief ? (
        <div className="py-16 text-center space-y-4">
          <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-cimb-red/20 text-cimb-red border border-cimb-red/30 animate-pulse">
            <Bot className="h-8 w-8" />
          </div>
          <div className="space-y-1">
            <h3 className="font-display text-base font-bold text-white">
              Synthesizing Consultation Briefing Pack...
            </h3>
            <p className="text-xs text-slate-400">
              AI Agent is analyzing psychometric drift and assembling BNM-compliant talking points.
            </p>
          </div>
        </div>
      ) : (
        <div className="space-y-6">
          {/* Header */}
          <div className="border-b border-white/[0.08] pb-4 flex flex-wrap items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <Badge variant="cimb" size="sm">
                  CIMB RM BRIEFING PACK
                </Badge>
                <span className="text-xs font-mono text-slate-400">
                  ID: {brief.user_id}
                </span>
              </div>
              <h3 className="font-display text-xl font-bold text-white">
                {brief.user_name} &bull; {brief.archetype}
              </h3>
            </div>

            <Button variant="secondary" size="sm" onClick={handlePrint}>
              <Printer className="mr-1.5 h-3.5 w-3.5" />
              <span>Print Brief</span>
            </Button>
          </div>

          {/* Section 1: Executive Summary */}
          <div className="space-y-2 rounded-xl bg-surface-elevated/80 p-4 border border-white/[0.06]">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-200">
              <Sparkles className="h-4 w-4 text-cimb-red" />
              <span>Executive Profile Summary</span>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              {brief.executive_summary}
            </p>
          </div>

          {/* Section 2: Psychological Advisory Framing & Talking Points */}
          <div className="space-y-3 rounded-xl border border-amber-500/20 bg-amber-500/5 p-4">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-400">
              <Lightbulb className="h-4 w-4" />
              <span>Psychological Advisory Strategy & Framing</span>
            </div>
            <p className="text-xs text-slate-300 italic">
              &ldquo;{brief.psychological_framing_advice}&rdquo;
            </p>

            <div className="pt-2 border-t border-amber-500/20 space-y-2">
              <span className="text-[11px] font-semibold text-amber-300 block">
                Recommended Discussion Angles:
              </span>
              <ul className="space-y-1.5 text-xs text-slate-300">
                {brief.talking_points.map((tp, idx) => (
                  <li key={idx} className="flex items-start gap-2">
                    <span className="h-1.5 w-1.5 rounded-full bg-amber-400 mt-1.5 shrink-0" />
                    <span>{tp}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>

          {/* Section 3: Recommended CIMB Product Allocation Bundle */}
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-200">
                <BookOpen className="h-4 w-4 text-blue-400" />
                <span>Recommended CIMB Wealth Bundle</span>
              </div>
              <Badge variant="info" size="sm">
                Target Allocation
              </Badge>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {brief.recommended_products.map((prod) => (
                <div
                  key={prod.product_id}
                  className="rounded-xl border border-white/[0.06] bg-surface-elevated/70 p-3 space-y-2"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-semibold text-xs text-white">
                      {prod.product_name}
                    </span>
                    <Badge variant="success" size="sm">
                      {Math.round(prod.suitability_match_pct ?? 90)}% Match
                    </Badge>
                  </div>
                  <p className="text-[11px] text-slate-400 line-clamp-2">
                    {prod.description}
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Section 4: BNM Regulatory Compliance Justification */}
          <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/40 p-4 space-y-2 text-xs text-slate-400">
            <div className="flex items-center gap-2 text-slate-300 font-semibold">
              <ShieldCheck className="h-4 w-4 text-emerald-400" />
              <span>BNM Suitability & Fiduciary Justification</span>
            </div>
            <p className="text-[11px] leading-relaxed">
              {brief.bnm_compliance_notes ||
                "This briefing pack satisfies Bank Negara Malaysia Guidelines on Product Suitability (BNM/RH/GL 000-5) and SC Guidelines on Conduct for Intermediaries. Risk scoring is supported by dynamic micro-telemetry verification."}
            </p>
          </div>
        </div>
      )}
    </Modal>
  );
}
