"use client";

import * as React from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ArrowRight, Brain, Search, Sparkles, UserCheck } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Input } from "@/components/ui/Input";
import { Badge } from "@/components/ui/Badge";
import { ARCHETYPE_META, ArchetypeEnum } from "@/types";

export default function DNADirectoryPage() {
  const router = useRouter();
  const [sessionIdInput, setSessionIdInput] = React.useState<string>("");

  const handleLookup = (e: React.FormEvent) => {
    e.preventDefault();
    if (!sessionIdInput.trim()) return;
    router.push(`/dna/${encodeURIComponent(sessionIdInput.trim())}`);
  };

  return (
    <div className="min-h-[calc(100vh-4rem)] py-12 px-4 sm:px-6 lg:px-8 max-w-5xl mx-auto space-y-12">
      {/* Hero */}
      <div className="text-center space-y-4 max-w-2xl mx-auto">
        <Badge variant="cimb" size="md">
          FinDNA Intelligence Portal
        </Badge>
        <h1 className="font-display text-3xl sm:text-4xl font-extrabold text-white">
          Access Your Financial DNA Profile
        </h1>
        <p className="text-sm text-slate-300 leading-relaxed">
          Retrieve your behavioral psychometric profile using your Assessment Session ID or start a new mission simulation.
        </p>

        {/* Lookup Form */}
        <form onSubmit={handleLookup} className="flex items-center gap-3 max-w-md mx-auto pt-4">
          <Input
            type="text"
            placeholder="Enter Session ID (e.g. sess_cimb_...)"
            value={sessionIdInput}
            onChange={(e) => setSessionIdInput(e.target.value)}
            className="flex-1"
          />
          <Button type="submit" variant="primary">
            <Search className="mr-1.5 h-4 w-4" />
            Lookup
          </Button>
        </form>
      </div>

      {/* Or Launch New Assessment */}
      <Card variant="cimb" className="p-8 text-center sm:text-left sm:flex sm:items-center sm:justify-between rounded-3xl">
        <div className="space-y-1 max-w-lg">
          <h3 className="font-display text-xl font-bold text-white">
            Haven&apos;t taken the assessment yet?
          </h3>
          <p className="text-xs text-slate-300">
            Complete the 4 interactive behavioral missions (approx. 3 minutes) to unlock your 6-axis psychometric radar.
          </p>
        </div>
        <Link href="/assessment" className="pt-4 sm:pt-0 block">
          <Button variant="primary" size="lg">
            <Brain className="mr-2 h-4 w-4" />
            Start Missions Arena
          </Button>
        </Link>
      </Card>

      {/* Archetype Directory Showcase */}
      <div className="space-y-6">
        <div className="flex items-center justify-between border-b border-white/[0.08] pb-4">
          <div>
            <h2 className="font-display text-xl font-bold text-slate-100">
              The 6 Behavioral Archetypes
            </h2>
            <p className="text-xs text-slate-400">
              Institutional classification mapped from decision latency and volatility response.
            </p>
          </div>
          <Link href="/archetypes" className="text-xs font-semibold text-cimb-red hover:underline">
            View Full Taxonomy &rarr;
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {Object.values(ARCHETYPE_META).map((meta) => (
            <Card
              key={meta.id}
              variant="interactive"
              className={`p-6 space-y-4 ${meta.accent_border}`}
            >
              <div className="flex items-center justify-between">
                <Badge variant={meta.badge_variant} size="sm">
                  {meta.name}
                </Badge>
                <span className="text-[11px] font-mono text-slate-500 uppercase">
                  {meta.risk_tier} Tier
                </span>
              </div>
              <p className="text-xs text-slate-300 leading-relaxed italic">
                &ldquo;{meta.tagline}&rdquo;
              </p>
            </Card>
          ))}
        </div>
      </div>
    </div>
  );
}
