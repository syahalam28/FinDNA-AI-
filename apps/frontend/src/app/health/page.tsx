"use client";

import * as React from "react";
import { Activity, Database, RefreshCw, Server, ShieldCheck } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { apiClient } from "@/lib/api";
import { SystemHealthResponse } from "@/types";

export default function HealthPage() {
  const [healthData, setHealthData] = React.useState<SystemHealthResponse | null>(null);
  const [correlationId, setCorrelationId] = React.useState<string | null>(null);
  const [latencyMs, setLatencyMs] = React.useState<number | null>(null);
  const [isLoading, setIsLoading] = React.useState(false);
  const [error, setError] = React.useState<string | null>(null);

  const fetchHealth = React.useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const res = await apiClient<SystemHealthResponse>("/api/v1/health");
      setHealthData(res.data);
      setCorrelationId(res.correlationId);
      setLatencyMs(res.responseTimeMs);
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);
      } else {
        setError("Unknown error fetching system diagnostics.");
      }
    } finally {
      setIsLoading(false);
    }
  }, []);

  React.useEffect(() => {
    fetchHealth();
  }, [fetchHealth]);

  return (
    <div className="max-w-4xl mx-auto py-12 px-4 sm:px-6 lg:px-8 space-y-8">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-white/[0.08] pb-6">
        <div>
          <Badge variant="cimb" size="sm" className="mb-2">
            RFC 7807 & Telemetry
          </Badge>
          <h1 className="font-display text-3xl font-bold text-white">System Health & Telemetry</h1>
          <p className="text-xs text-slate-400 mt-1">
            Real-time diagnostics probe for FinDNA AI FastAPI backend & database connectivity.
          </p>
        </div>
        <Button onClick={fetchHealth} isLoading={isLoading} variant="secondary" size="sm" className="gap-2 self-start sm:self-auto">
          <RefreshCw className="h-4 w-4" /> Refresh Probe
        </Button>
      </div>

      {error && (
        <div className="p-4 rounded-xl border border-status-danger/30 bg-status-danger/10 text-xs text-status-danger">
          <p className="font-bold">Diagnostics Error:</p>
          <p className="mt-1">{error}</p>
        </div>
      )}

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-6">
        {/* Overall Status */}
        <Card className="p-6 space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-400">API Status</span>
            <Server className="h-5 w-5 text-slate-500" />
          </div>
          <div className="flex items-center gap-2">
            <Badge variant={healthData?.status === "healthy" ? "success" : "danger"} size="lg">
              {healthData?.status ?? "PROBING"}
            </Badge>
          </div>
          <p className="font-mono text-[11px] text-slate-500">
            Version: {healthData?.version ?? "..."}
          </p>
        </Card>

        {/* Database Status */}
        <Card className="p-6 space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-400">Database</span>
            <Database className="h-5 w-5 text-slate-500" />
          </div>
          <div className="flex items-center gap-2">
            <Badge
              variant={healthData?.database.status === "connected" ? "success" : "danger"}
              size="lg"
            >
              {healthData?.database.status ?? "PROBING"}
            </Badge>
          </div>
          <p className="font-mono text-[11px] text-slate-500">
            DB Ping: {healthData?.database.latency_ms ? `${healthData.database.latency_ms}ms` : "..."}
          </p>
        </Card>

        {/* HTTP Probe Latency */}
        <Card className="p-6 space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-400">Roundtrip Latency</span>
            <Activity className="h-5 w-5 text-slate-500" />
          </div>
          <p className="font-mono text-2xl font-bold text-white">
            {latencyMs !== null ? `${latencyMs.toFixed(1)}ms` : "..."}
          </p>
          <p className="font-mono text-[11px] text-slate-500">
            Env: {healthData?.environment ?? "..."}
          </p>
        </Card>
      </div>

      {correlationId && (
        <Card glass className="p-6 space-y-2">
          <span className="text-xs font-semibold uppercase text-slate-400">
            Active Trace Header (X-Correlation-ID)
          </span>
          <p className="font-mono text-xs text-cimb-red break-all bg-surface-primary/80 p-3 rounded-lg border border-white/[0.06]">
            {correlationId}
          </p>
        </Card>
      )}
    </div>
  );
}
