"use client";

import * as React from "react";
import { Clock, MousePointerClick, ShieldAlert, Sparkles } from "lucide-react";
import { Badge } from "@/components/ui/Badge";
import { Progress } from "@/components/ui/Progress";

interface MissionHeaderProps {
  missionNumber: number; // 1, 2, 3, 4
  totalMissions?: number;
  title: string;
  subtitle: string;
  category: string;
  hoverSwitches?: number;
  jitterClicks?: number;
}

export function MissionHeader({
  missionNumber,
  totalMissions = 4,
  title,
  subtitle,
  category,
  hoverSwitches = 0,
  jitterClicks = 0,
}: MissionHeaderProps) {
  const [elapsedSec, setElapsedSec] = React.useState<number>(0);

  React.useEffect(() => {
    setElapsedSec(0);
    const interval = setInterval(() => {
      setElapsedSec((prev) => prev + 1);
    }, 1000);
    return () => clearInterval(interval);
  }, [missionNumber]);

  const progressPct = ((missionNumber - 1) / totalMissions) * 100 + (1 / totalMissions) * 50;

  return (
    <div className="w-full space-y-4 rounded-2xl border border-white/[0.08] bg-surface-card/90 p-5 backdrop-blur-md shadow-card">
      {/* Top Bar: Mission Tracker & Telemetry HUD */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-white/[0.06] pb-3">
        <div className="flex items-center gap-2.5">
          <Badge variant="cimb" size="md" className="font-mono">
            MISSION 0{missionNumber} / 0{totalMissions}
          </Badge>
          <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
            {category}
          </span>
        </div>

        {/* Telemetry HUD */}
        <div className="flex items-center gap-3 text-xs font-mono text-slate-400">
          <div className="flex items-center gap-1 rounded-lg bg-surface-elevated/80 px-2.5 py-1 border border-white/[0.05]">
            <Clock className="h-3.5 w-3.5 text-cimb-red" />
            <span>{elapsedSec}s</span>
          </div>

          {hoverSwitches > 0 && (
            <div className="hidden sm:flex items-center gap-1 rounded-lg bg-surface-elevated/80 px-2.5 py-1 border border-amber-500/20 text-amber-300">
              <MousePointerClick className="h-3.5 w-3.5 text-amber-400" />
              <span>{hoverSwitches} switches</span>
            </div>
          )}

          {jitterClicks > 0 && (
            <div className="flex items-center gap-1 rounded-lg bg-red-500/10 px-2.5 py-1 border border-red-500/30 text-red-300">
              <ShieldAlert className="h-3.5 w-3.5 text-red-400 animate-pulse" />
              <span>Jitter Stress</span>
            </div>
          )}

          <div className="hidden md:flex items-center gap-1 text-[11px] text-slate-500">
            <Sparkles className="h-3 w-3 text-cimb-red" />
            <span>FinDNA Telemetry Active</span>
          </div>
        </div>
      </div>

      {/* Narrative Headline */}
      <div className="space-y-1">
        <h1 className="font-display text-2xl sm:text-3xl font-bold tracking-tight text-white">
          {title}
        </h1>
        <p className="text-sm text-slate-400 leading-relaxed max-w-3xl">{subtitle}</p>
      </div>

      {/* Progress Bar */}
      <div className="space-y-1.5 pt-1">
        <div className="flex justify-between text-[11px] font-mono text-slate-400">
          <span>Overall Arena Progress</span>
          <span>{Math.round(progressPct)}%</span>
        </div>
        <Progress value={progressPct} max={100} variant="cimb" className="h-1.5" />
      </div>
    </div>
  );
}
