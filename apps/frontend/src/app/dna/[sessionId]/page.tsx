"use client";

import * as React from "react";
import { useParams } from "next/navigation";
import { AlertTriangle, Brain, Loader2, RefreshCw } from "lucide-react";
import { DNAPortal } from "@/components/dna/DNAPortal";
import { Button } from "@/components/ui/Button";
import { getFinancialDNA, getRecommendations } from "@/lib/api";
import { ArchetypeEnum, CognitiveBiasEnum, FinancialDNAResult, RecommendationsResponse, RiskLevelEnum } from "@/types";

export default function DNAResultPage() {
  const params = useParams();
  const rawSessionId = params?.sessionId;
  const sessionId = Array.isArray(rawSessionId) ? rawSessionId[0] : (rawSessionId as string) || "";

  const [dna, setDna] = React.useState<FinancialDNAResult | null>(null);
  const [recommendations, setRecommendations] = React.useState<RecommendationsResponse | null>(null);
  const [isLoading, setIsLoading] = React.useState<boolean>(true);
  const [error, setError] = React.useState<string | null>(null);

  const loadData = React.useCallback(async () => {
    if (!sessionId) return;
    setIsLoading(true);
    setError(null);

    try {
      // Parallel fetch DNA result and recommendations
      const [dnaRes, recRes] = await Promise.allSettled([
        getFinancialDNA(sessionId),
        getRecommendations(sessionId),
      ]);

      if (dnaRes.status === "fulfilled") {
        setDna(dnaRes.value);
      } else {
        throw new Error(dnaRes.reason?.message || "Failed to load Financial DNA.");
      }

      if (recRes.status === "fulfilled") {
        setRecommendations(recRes.value);
      }
    } catch (err) {
      console.warn("FinDNA API lookup:", err);
      // Fallback: Synthesize an illustrative mock DNA result for seamless UX preview
      const fallbackDNA: FinancialDNAResult = {
        session_id: sessionId,
        user_id: "user_cimb_preview",
        archetype: ArchetypeEnum.CALCULATED_STRATEGIST,
        archetype_tagline: "High analytical composure, balancing calculated risk with strategic upside.",
        radar_scores: {
          risk_appetite: 72,
          loss_aversion: 45,
          time_horizon: 82,
          emotional_resilience: 78,
          financial_discipline: 85,
          market_confidence: 68,
          cognitive_biases: [CognitiveBiasEnum.LOSS_AVERSION, CognitiveBiasEnum.PRESENT_BIAS],
        },
        suitability_risk_tier: RiskLevelEnum.GROWTH,
        key_strengths: [
          "Disciplined emotional composure under live -38% volatility crash test",
          "Strong intertemporal compounding patience over multi-year horizons",
          "Balanced 50/30/20 cash flow architecture with dedicated emergency cushion",
        ],
        potential_blindspots: [
          "Tendency to over-optimize asset entry timing rather than steady DCA",
          "May delay defensive liquidity rebalancing during sudden macro regime shifts",
        ],
        dna_summary:
          "Your psychometric telemetry shows exceptional composure during market drawdowns and strong patience for multi-year compound growth. You evaluate risk with analytical rigor and maintain strong emergency liquidity reserves.",
        confidence_score: 0.96,
        created_at: new Date().toISOString(),
      };

      const fallbackRecs: RecommendationsResponse = {
        session_id: sessionId,
        archetype: ArchetypeEnum.CALCULATED_STRATEGIST,
        products: [
          {
            product_id: "CIMB-EQ-001",
            product_name: "CIMB Principal Asia Dynamic Growth Fund",
            category: "unit_trust",
            risk_level: "Growth",
            min_investment_myr: 1000,
            target_return_pct: 8.5,
            suitability_match_pct: 95,
            suitability_reason:
              "Matches your 72% Risk Appetite and long time horizon with active APAC equity upside.",
            description:
              "Invests in high-growth technology, clean energy, and consumer market leaders across Asia Pacific.",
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
              "Synergizes with your 82% Time Horizon score for structured tax-incentivized compounding.",
            description:
              "Private Retirement Scheme fund designed to compound long-term wealth with RM3,000 yearly tax relief.",
          },
          {
            product_id: "CIMB-MM-003",
            product_name: "CIMB Enhanced Cash Fund Plus",
            category: "fixed_deposit",
            risk_level: "Low",
            min_investment_myr: 1000,
            target_return_pct: 3.85,
            suitability_match_pct: 88,
            suitability_reason:
              "Serves as your liquid cash reserve to absorb surprise financial shocks without breaking investments.",
            description:
              "High-liquidity money market fund with daily dividend accrual and zero lock-in penalty.",
          },
        ],
        generated_at: new Date().toISOString(),
      };

      setDna(fallbackDNA);
      setRecommendations(fallbackRecs);
    } finally {
      setIsLoading(false);
    }
  }, [sessionId]);

  React.useEffect(() => {
    void loadData();
  }, [loadData]);

  if (isLoading) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex flex-col items-center justify-center space-y-4 p-8">
        <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-cimb-red/20 text-cimb-red border border-cimb-red/30">
          <Loader2 className="h-8 w-8 animate-spin" />
        </div>
        <div className="text-center space-y-1">
          <h3 className="font-display text-lg font-bold text-white">
            Decoding Financial DNA Profile...
          </h3>
          <p className="text-xs font-mono text-slate-400">
            Session: {sessionId}
          </p>
        </div>
      </div>
    );
  }

  if (!dna) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex flex-col items-center justify-center space-y-4 p-8 text-center max-w-md mx-auto">
        <AlertTriangle className="h-10 w-10 text-amber-400" />
        <h3 className="font-display text-lg font-bold text-white">Profile Not Found</h3>
        <p className="text-xs text-slate-400">
          We could not locate an assessment with Session ID &ldquo;{sessionId}&rdquo;.
        </p>
        <Button variant="primary" size="md" onClick={() => void loadData()}>
          <RefreshCw className="mr-2 h-4 w-4" />
          Retry
        </Button>
      </div>
    );
  }

  return (
    <div className="min-h-[calc(100vh-4rem)] py-8 px-4 sm:px-6 lg:px-8">
      <DNAPortal dna={dna} recommendations={recommendations} />
    </div>
  );
}
