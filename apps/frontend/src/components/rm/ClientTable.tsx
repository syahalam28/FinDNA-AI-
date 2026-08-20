"use client";

import * as React from "react";
import Link from "next/link";
import {
  AlertTriangle,
  ArrowUpDown,
  Bot,
  CheckCircle2,
  ExternalLink,
  Eye,
  Filter,
  Search,
  ShieldAlert,
  Sparkles,
} from "lucide-react";
import { Card } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Badge } from "@/components/ui/Badge";
import { ClientSummary } from "@/types";
import { formatDate, getArchetypeMeta } from "@/lib/utils";

interface ClientTableProps {
  clients: ClientSummary[];
  isLoading?: boolean;
  search: string;
  archetypeFilter: string;
  driftOnly: boolean;
  onSearchChange: (val: string) => void;
  onArchetypeChange: (val: string) => void;
  onDriftToggle: (val: boolean) => void;
  onGenerateBrief: (client: ClientSummary) => void;
}

export function ClientTable({
  clients,
  isLoading = false,
  search,
  archetypeFilter,
  driftOnly,
  onSearchChange,
  onArchetypeChange,
  onDriftToggle,
  onGenerateBrief,
}: ClientTableProps) {
  return (
    <Card variant="default" className="p-6 space-y-6">
      {/* Search and Filters Strip */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-4">
        <div className="flex flex-wrap items-center gap-3 flex-1 min-w-[280px]">
          {/* Search Box */}
          <div className="relative flex-1 max-w-sm">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <Input
              type="text"
              placeholder="Search by client name or ID..."
              value={search}
              onChange={(e) => onSearchChange(e.target.value)}
              className="pl-10"
            />
          </div>

          {/* Archetype Filter Dropdown */}
          <select
            value={archetypeFilter}
            onChange={(e) => onArchetypeChange(e.target.value)}
            aria-label="Filter by Archetype"
            className="h-11 rounded-[10px] border border-surface-accent bg-surface-elevated px-3 py-2 text-xs font-semibold text-slate-200 focus:outline-none focus:ring-2 focus:ring-cimb-red"
          >
            <option value="">All Archetypes</option>
            <option value="Calculated Strategist">Calculated Strategist</option>
            <option value="Cautious Preserver">Cautious Preserver</option>
            <option value="Dynamic Visionary">Dynamic Visionary</option>
            <option value="Disciplined Builder">Disciplined Builder</option>
            <option value="Impulsive Opportunist">Impulsive Opportunist</option>
            <option value="Balanced Explorer">Balanced Explorer</option>
          </select>
        </div>

        {/* Drift Only Checkbox */}
        <div className="flex items-center gap-2">
          <label className="flex items-center gap-2 cursor-pointer text-xs font-semibold text-slate-300">
            <input
              type="checkbox"
              checked={driftOnly}
              onChange={(e) => onDriftToggle(e.target.checked)}
              className="h-4 w-4 rounded border-slate-700 bg-surface-elevated text-cimb-red focus:ring-cimb-red"
            />
            <span className="flex items-center gap-1.5">
              <ShieldAlert className="h-3.5 w-3.5 text-amber-400" />
              <span>Drift Alerts Only</span>
            </span>
          </label>
        </div>
      </div>

      {/* Table of Clients */}
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="border-b border-white/[0.08] text-[11px] font-mono uppercase tracking-wider text-slate-400">
              <th className="py-3 px-4">Client Name & ID</th>
              <th className="py-3 px-4">FinDNA Archetype</th>
              <th className="py-3 px-4">Suitability Tier</th>
              <th className="py-3 px-4">Behavioral Drift</th>
              <th className="py-3 px-4">Last Assessment</th>
              <th className="py-3 px-4 text-right">Consultation Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/[0.05] text-xs">
            {isLoading ? (
              <tr>
                <td colSpan={6} className="py-12 text-center text-slate-400 font-mono">
                  Loading client roster and psychometric indices...
                </td>
              </tr>
            ) : clients.length === 0 ? (
              <tr>
                <td colSpan={6} className="py-12 text-center text-slate-400">
                  No clients found matching the selected filters.
                </td>
              </tr>
            ) : (
              clients.map((c) => {
                const meta = getArchetypeMeta(c.archetype);
                const hasDrift = c.drift_summary?.drift_detected;

                return (
                  <tr
                    key={c.user_id}
                    className="hover:bg-white/[0.02] transition-colors group"
                  >
                    {/* Client Info */}
                    <td className="py-4 px-4">
                      <div className="space-y-0.5">
                        <span className="font-semibold text-white block">
                          {c.user_name}
                        </span>
                        <span className="font-mono text-[11px] text-slate-500">
                          {c.user_id}
                        </span>
                      </div>
                    </td>

                    {/* Archetype Badge */}
                    <td className="py-4 px-4">
                      <div className="flex items-center gap-2">
                        <span
                          className="h-2.5 w-2.5 rounded-full"
                          style={{ backgroundColor: meta.badge_color }}
                        />
                        <span className="font-medium text-slate-200">{c.archetype}</span>
                      </div>
                    </td>

                    {/* Risk Tier */}
                    <td className="py-4 px-4">
                      <Badge variant="cimb" size="sm">
                        {c.risk_tier}
                      </Badge>
                    </td>

                    {/* Behavioral Drift Status */}
                    <td className="py-4 px-4">
                      {hasDrift ? (
                        <div className="inline-flex items-center gap-1.5 rounded-full bg-amber-500/10 border border-amber-500/30 px-2.5 py-0.5 text-[11px] font-mono text-amber-300">
                          <ShieldAlert className="h-3 w-3 text-amber-400" />
                          <span>Drift (+{c.drift_summary?.drift_magnitude ?? "16"} pts)</span>
                        </div>
                      ) : (
                        <div className="inline-flex items-center gap-1.5 text-slate-400 text-[11px]">
                          <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400" />
                          <span>Stable</span>
                        </div>
                      )}
                    </td>

                    {/* Last Assessment */}
                    <td className="py-4 px-4 font-mono text-[11px] text-slate-400">
                      {formatDate(c.last_assessed || c.completed_at || new Date().toISOString())}
                    </td>

                    {/* Actions */}
                    <td className="py-4 px-4 text-right">
                      <div className="flex items-center justify-end gap-2">
                        <Button
                          variant="secondary"
                          size="sm"
                          onClick={() => onGenerateBrief(c)}
                          className="hover:border-cimb-red/40"
                        >
                          <Bot className="mr-1.5 h-3.5 w-3.5 text-cimb-red" />
                          <span>AI Brief</span>
                        </Button>

                        {c.latest_session_id && (
                          <Link href={`/dna/${c.latest_session_id}`}>
                            <Button variant="ghost" size="sm" title="View FinDNA">
                              <Eye className="h-3.5 w-3.5 text-slate-400 hover:text-white" />
                            </Button>
                          </Link>
                        )}
                      </div>
                    </td>
                  </tr>
                );
              })
            )}
          </tbody>
        </table>
      </div>
    </Card>
  );
}
