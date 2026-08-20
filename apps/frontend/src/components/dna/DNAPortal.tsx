"use client";

import * as React from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import {
  ArrowLeft,
  Bot,
  Download,
  FileSpreadsheet,
  Layers,
  MessageSquare,
  RefreshCw,
  Share2,
  Sparkles,
  Users,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { ArchetypeCard } from "./ArchetypeCard";
import { RadarChart } from "./RadarChart";
import { DNAExplanation } from "./DNAExplanation";
import { ProductShelf } from "@/components/recommendations/ProductShelf";
import { CoachDrawer } from "@/components/coach/CoachDrawer";
import { FinancialDNAResult, RecommendationsResponse } from "@/types";

interface DNAPortalProps {
  dna: FinancialDNAResult;
  recommendations?: RecommendationsResponse | null;
}

export function DNAPortal({ dna, recommendations }: DNAPortalProps) {
  const [isCoachOpen, setIsCoachOpen] = React.useState<boolean>(false);

  const handlePrint = () => {
    if (typeof window !== "undefined") {
      window.print();
    }
  };

  return (
    <div className="w-full max-w-6xl mx-auto space-y-8 pb-16">
      {/* Top Action Nav */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-4">
        <Link
          href="/assessment"
          className="inline-flex items-center gap-2 text-xs font-semibold text-slate-400 hover:text-white transition-colors"
        >
          <ArrowLeft className="h-4 w-4" />
          <span>Retake Arena Missions</span>
        </Link>

        <div className="flex items-center gap-3">
          <Button variant="secondary" size="sm" onClick={handlePrint}>
            <Download className="mr-1.5 h-3.5 w-3.5" />
            <span>Export Brief</span>
          </Button>

          <Button
            variant="primary"
            size="sm"
            onClick={() => setIsCoachOpen(true)}
            className="shadow-cimb-glow"
          >
            <Bot className="mr-1.5 h-3.5 w-3.5" />
            <span>Consult AI Coach</span>
          </Button>
        </div>
      </div>

      {/* Main Archetype Hero & Narrative */}
      <motion.div
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.4 }}
      >
        <ArchetypeCard dna={dna} />
      </motion.div>

      {/* Psychometric Radar Section */}
      <div className="grid grid-cols-1 lg:grid-cols-5 gap-6">
        <Card variant="elevated" className="lg:col-span-3 p-6 space-y-4">
          <div className="flex items-center justify-between border-b border-white/[0.08] pb-3">
            <div className="space-y-0.5">
              <h3 className="font-display text-base font-bold text-slate-100">
                FinDNA 6-Axis Radar Visualizer
              </h3>
              <p className="text-xs text-slate-400">
                Comparison against Malaysian Investor Benchmark
              </p>
            </div>
            <span className="font-mono text-xs text-cimb-red font-bold">
              Confidence: {Math.round((dna.confidence_score ?? 0.95) * 100)}%
            </span>
          </div>

          <RadarChart scores={dna.radar_scores} />
        </Card>

        {/* Dimension Breakdown Card */}
        <div className="lg:col-span-2 space-y-6">
          <DNAExplanation scores={dna.radar_scores} />
        </div>
      </div>

      {/* Recommended CIMB Wealth Shelf */}
      {recommendations && recommendations.products && recommendations.products.length > 0 && (
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.4, delay: 0.1 }}
          className="pt-4"
        >
          <ProductShelf
            products={recommendations.products}
            archetype={dna.archetype}
          />
        </motion.div>
      )}

      {/* Bottom Relationship Manager & Advisory CTA */}
      <Card variant="default" className="p-8 text-center sm:text-left space-y-4 sm:space-y-0 sm:flex sm:items-center sm:justify-between rounded-2xl border-cimb-red/30 bg-gradient-to-r from-cimb-red/10 via-surface-card to-surface-card">
        <div className="space-y-1 max-w-xl">
          <h4 className="font-display text-lg font-bold text-white">
            Schedule a CIMB Wealth Consultation
          </h4>
          <p className="text-xs text-slate-300 leading-relaxed">
            Your licensed Relationship Manager has access to this Financial DNA profile and can structure an optimized portfolio tailored to your psychological risk parameters.
          </p>
        </div>

        <div className="flex items-center justify-center gap-3">
          <Link href="/rm">
            <Button variant="secondary" size="md">
              <Users className="mr-2 h-4 w-4" />
              <span>RM View</span>
            </Button>
          </Link>
          <Button variant="primary" size="md" onClick={() => setIsCoachOpen(true)}>
            <Sparkles className="mr-2 h-4 w-4" />
            <span>Ask Coach</span>
          </Button>
        </div>
      </Card>

      {/* Slide-over AI Coach Drawer */}
      <CoachDrawer
        isOpen={isCoachOpen}
        onClose={() => setIsCoachOpen(false)}
        sessionId={dna.session_id}
        archetype={dna.archetype}
      />
    </div>
  );
}
