"use client";

import { useCallback, useEffect, useState } from "react";
import { getRMClientBrief, getRMClientList } from "@/lib/api";
import { ClientSummary, RMBriefPack } from "@/types";

export function useRM() {
  const [clients, setClients] = useState<ClientSummary[]>([]);
  const [total, setTotal] = useState<number>(0);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  // Filters
  const [search, setSearch] = useState<string>("");
  const [archetypeFilter, setArchetypeFilter] = useState<string>("");
  const [driftOnly, setDriftOnly] = useState<boolean>(false);

  // Selected client consultation brief
  const [selectedBrief, setSelectedBrief] = useState<RMBriefPack | null>(null);
  const [isBriefLoading, setIsBriefLoading] = useState<boolean>(false);
  const [briefError, setBriefError] = useState<string | null>(null);

  const fetchClients = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const res = await getRMClientList({
        search: search.trim() || undefined,
        archetype: archetypeFilter || undefined,
        drift_only: driftOnly,
        limit: 50,
      });
      setClients(res.clients);
      setTotal(res.total);
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Failed to load RM client roster.";
      setError(msg);
    } finally {
      setIsLoading(false);
    }
  }, [search, archetypeFilter, driftOnly]);

  useEffect(() => {
    void fetchClients();
  }, [fetchClients]);

  const loadClientBrief = useCallback(async (userId: string) => {
    setIsBriefLoading(true);
    setBriefError(null);
    try {
      const brief = await getRMClientBrief(userId);
      setSelectedBrief(brief);
      return brief;
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Failed to generate AI briefing pack.";
      setBriefError(msg);
      throw err;
    } finally {
      setIsBriefLoading(false);
    }
  }, []);

  const clearBrief = useCallback(() => {
    setSelectedBrief(null);
    setBriefError(null);
  }, []);

  return {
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
  };
}
