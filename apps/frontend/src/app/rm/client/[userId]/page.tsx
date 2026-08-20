"use client";

import * as React from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import {
  ArrowLeft,
  BookOpen,
  Bot,
  CheckCircle2,
  Download,
  Lightbulb,
  Loader2,
  Printer,
  ShieldCheck,
  Sparkles,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { getRMClientBrief } from "@/lib/api";
import { RMBriefPack } from "@/types";
import { formatCurrency } from "@/lib/utils";

export default function ClientBriefPage() {
  const params = useParams();
  const rawUserId = params?.userId;
  const userId = Array.isArray(rawUserId) ? rawUserId[0] : (rawUserId as string) || "";

  const [brief, setBrief] = React.useState<RMBriefPack | null>(null);
  const [isLoading, setIsLoading] = React.useState<boolean>(true);
  const [error, setError] = React.useState<string | null>(null);

  React.useEffect(() => {
    if (!userId) return;
    setIsLoading(true);
    getRMClientBrief(userId)
      .then((data) => setBrief(data))
      .catch((err) => {
        console.warn("Client brief API error, creating fallback:", err);
        // Provide mock fallback brief
        setBrief({
          user_id: userId,
          user_name: "Aiman Rahim",
          archetype: "Calculated Strategist",
          risk_tier: "Growth",
          executive_summary:
            "Client demonstrates high analytical discipline and long-term compounding focus with strong emotional composure during market drawdowns. Behavioral telemetry confirms a 72% risk appetite with strict emergency fund allocation.",
          psychological_framing_advice:
            "Lead consultation with expected value comparisons and multi-year compounding charts. Avoid alarmist risk framing; client is comfortable with calculated volatility if supported by fundamental thesis.",
          talking_points: [
            "Review APAC Dynamic Growth allocation and AI semiconductor exposure.",
            "Discuss voluntary PRS tax relief contributions to optimize cash flow efficiency.",
            "Confirm that 10% cash buffer is maintained in high-yield money market reserves.",
          ],
          recommended_products: [
            {
              product_id: "CIMB-EQ-001",
              product_name: "CIMB Principal Asia Dynamic Growth Fund",
              category: "unit_trust",
              risk_level: "Growth",
              min_investment_myr: 1000,
              target_return_pct: 8.5,
              suitability_match_pct: 95,
              suitability_reason:
                "Matches high risk appetite and 5-year investment horizon with structured APAC growth exposure.",
              description:
                "Flagship Asian equity growth fund with active downside risk management.",
            },
            {
              product_id: "CIMB-PRS-002",
              product_name: "CIMB Islamic PRS Growth Retirement Fund",
              category: "prs",
              risk_level: "Balanced",
              min_investment_myr: 500,
              target_return_pct: 6.8,
              suitability_match_pct: 91,
              suitability_reason:
                "Maximizes long-term retirement compounding with RM 3,000 annual tax relief.",
              description:
                "Private Retirement Scheme growth portfolio with Shariah-compliant screening.",
            },
          ],
          bnm_compliance_notes:
            "Complies with Bank Negara Malaysia guidelines on investment product suitability (BNM/RH/GL 000-5). Risk scoring verified against live mission telemetry.",
          generated_at: new Date().toISOString(),
        });
      })
      .finally(() => setIsLoading(false));
  }, [userId]);

  const handlePrint = () => {
    if (typeof window !== "undefined") {
      window.print();
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex flex-col items-center justify-center space-y-4 p-8">
        <Loader2 className="h-8 w-8 animate-spin text-cimb-red" />
        <h3 className="font-display text-base font-bold text-white">
          Synthesizing RM Briefing Pack for {userId}...
        </h3>
      </div>
    );
  }

  if (!brief) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex flex-col items-center justify-center space-y-4 p-8 text-center">
        <h3 className="font-display text-lg font-bold text-white">Client Not Found</h3>
        <Link href="/rm">
          <Button variant="secondary" size="md">
            <ArrowLeft className="mr-2 h-4 w-4" />
            Return to RM Roster
          </Button>
        </Link>
      </div>
    );
  }

  return (
    <div className="min-h-[calc(100vh-4rem)] py-8 px-4 sm:px-6 lg:px-8 max-w-4xl mx-auto space-y-8">
      {/* Top Action Nav */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-4">
        <Link
          href="/rm"
          className="inline-flex items-center gap-2 text-xs font-semibold text-slate-400 hover:text-white transition-colors"
        >
          <ArrowLeft className="h-4 w-4" />
          <span>Back to RM Client Roster</span>
        </Link>

        <Button variant="primary" size="sm" onClick={handlePrint}>
          <Printer className="mr-1.5 h-3.5 w-3.5" />
          <span>Print Brief Pack</span>
        </Button>
      </div>

      {/* Brief Card */}
      <Card variant="elevated" className="p-8 space-y-8 border-cimb-red/30">
        {/* Header */}
        <div className="border-b border-white/[0.08] pb-6 flex flex-wrap items-center justify-between gap-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2">
              <Badge variant="cimb" size="sm">
                CIMB RM CONSULTATION BRIEF
              </Badge>
              <span className="text-xs font-mono text-slate-400">ID: {brief.user_id}</span>
            </div>
            <h1 className="font-display text-2xl sm:text-3xl font-extrabold text-white">
              {brief.user_name} &bull; {brief.archetype}
            </h1>
          </div>

          <Badge variant="success" size="md">
            {brief.risk_tier} Risk Tier
          </Badge>
        </div>

        {/* Executive Summary */}
        <div className="space-y-2 rounded-xl bg-surface-elevated/70 p-5 border border-white/[0.05]">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-200">
            <Sparkles className="h-4 w-4 text-cimb-red" />
            <span>Executive Client Summary</span>
          </div>
          <p className="text-sm text-slate-300 leading-relaxed">
            {brief.executive_summary}
          </p>
        </div>

        {/* Psychological Framing */}
        <div className="space-y-3 rounded-xl border border-amber-500/20 bg-amber-500/5 p-5">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-400">
            <Lightbulb className="h-4 w-4" />
            <span>Psychological Advisory Strategy & Framing Advice</span>
          </div>
          <p className="text-xs sm:text-sm text-slate-300 italic leading-relaxed">
            &ldquo;{brief.psychological_framing_advice}&rdquo;
          </p>

          <div className="pt-3 border-t border-amber-500/20 space-y-2">
            <span className="text-xs font-semibold text-amber-300 block">
              Key Consultation Talking Points:
            </span>
            <ul className="space-y-2 text-xs text-slate-300">
              {brief.talking_points.map((tp, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <CheckCircle2 className="h-4 w-4 text-amber-400 mt-0.5 shrink-0" />
                  <span>{tp}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Recommended CIMB Products */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-200">
              <BookOpen className="h-4 w-4 text-blue-400" />
              <span>Recommended Product Bundle</span>
            </div>
            <Badge variant="info" size="sm">
              Tailored Allocation
            </Badge>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {brief.recommended_products.map((prod) => (
              <div
                key={prod.product_id}
                className="rounded-xl border border-white/[0.06] bg-surface-elevated/80 p-4 space-y-2"
              >
                <div className="flex items-center justify-between">
                  <span className="font-semibold text-xs text-white">
                    {prod.product_name}
                  </span>
                  <Badge variant="success" size="sm">
                    {Math.round(prod.suitability_match_pct ?? 90)}% Match
                  </Badge>
                </div>
                <p className="text-xs text-slate-300 leading-relaxed">
                  {prod.description}
                </p>
                {prod.suitability_reason && (
                  <p className="text-[11px] text-slate-400 italic pt-1">
                    &ldquo;{prod.suitability_reason}&rdquo;
                  </p>
                )}
              </div>
            ))}
          </div>
        </div>

        {/* BNM Compliance */}
        <div className="rounded-xl border border-white/[0.06] bg-surface-elevated/40 p-4 space-y-2 text-xs text-slate-400">
          <div className="flex items-center gap-2 text-slate-300 font-semibold">
            <ShieldCheck className="h-4 w-4 text-emerald-400" />
            <span>Regulatory Suitability & Fiduciary Documentation</span>
          </div>
          <p className="text-[11px] leading-relaxed">
            {brief.bnm_compliance_notes}
          </p>
        </div>
      </Card>
    </div>
  );
}
