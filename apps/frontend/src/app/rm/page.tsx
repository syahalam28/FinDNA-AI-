"use client";

import * as React from "react";
import { Award, Bot, RefreshCw, Shield, Sparkles, Users } from "lucide-react";
import { RMStatsCards } from "@/components/rm/RMStatsCards";
import { DriftAlertBanner } from "@/components/rm/DriftAlertBanner";
import { ClientTable } from "@/components/rm/ClientTable";
import { RMBriefModal } from "@/components/rm/RMBriefModal";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { useRM } from "@/hooks/useRM";
import { ClientSummary } from "@/types";

export default function RMDashboardPage() {
  const {
    clients,
    total,
    isLoading,
    error,
    search,
    archetypeFilter,
    driftOnly,
    selectedBrief,
    isBriefLoading,
    briefError,
    setSearch,
    setArchetypeFilter,
    setDriftOnly,
    fetchClients,
    loadClientBrief,
    clearBrief,
  } = useRM();

  const [isModalOpen, setIsModalOpen] = React.useState<boolean>(false);

  const handleGenerateBrief = async (client: ClientSummary) => {
    setIsModalOpen(true);
    await loadClientBrief(client.user_id);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
    clearBrief();
  };

  const driftClients = clients.filter((c) => c.drift_summary?.drift_detected);

  return (
    <div className="min-h-[calc(100vh-4rem)] py-8 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto space-y-8">
      {/* Page Header */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-6">
        <div className="space-y-1">
          <div className="flex items-center gap-2.5">
            <Badge variant="cimb" size="md">
              CIMB Premier Banking
            </Badge>
            <span className="text-xs font-mono text-slate-400">
              Relationship Manager Intelligence Portal
            </span>
          </div>
          <h1 className="font-display text-2xl sm:text-4xl font-extrabold text-white">
            Client Behavioral DNA Roster
          </h1>
          <p className="text-xs sm:text-sm text-slate-300">
            Real-time psychometric drift monitoring, AI consultation briefing generation, and BNM suitability alignment.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <Button
            variant="secondary"
            size="sm"
            onClick={() => void fetchClients()}
            isLoading={isLoading}
          >
            <RefreshCw className="mr-1.5 h-3.5 w-3.5" />
            <span>Refresh Roster</span>
          </Button>
        </div>
      </div>

      {/* Top Stats Cards */}
      <RMStatsCards clients={clients} total={total} />

      {/* Drift Alert Banner */}
      <DriftAlertBanner
        driftClients={driftClients}
        onReviewClient={handleGenerateBrief}
      />

      {/* Main Client Roster Table */}
      <ClientTable
        clients={clients}
        isLoading={isLoading}
        search={search}
        archetypeFilter={archetypeFilter}
        driftOnly={driftOnly}
        onSearchChange={setSearch}
        onArchetypeChange={setArchetypeFilter}
        onDriftToggle={setDriftOnly}
        onGenerateBrief={handleGenerateBrief}
      />

      {/* AI Consultation Briefing Pack Modal */}
      <RMBriefModal
        brief={selectedBrief}
        isOpen={isModalOpen}
        onClose={handleCloseModal}
        isLoading={isBriefLoading}
      />
    </div>
  );
}
