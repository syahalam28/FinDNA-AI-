"use client";

import * as React from "react";
import { AlertOctagon, RotateCcw } from "lucide-react";
import { Button } from "@/components/ui/Button";

export default function ErrorBoundary({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  React.useEffect(() => {
    console.error("FinDNA Frontend Error Boundary Caught Exception:", error);
  }, [error]);

  return (
    <div className="min-h-[70vh] flex items-center justify-center px-4">
      <div className="max-w-md w-full text-center space-y-6 rounded-2xl border border-status-danger/30 bg-surface-card p-8 shadow-card">
        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-status-danger/10 text-status-danger border border-status-danger/30">
          <AlertOctagon className="h-7 w-7" />
        </div>
        <div className="space-y-2">
          <span className="font-mono text-xs font-bold text-status-danger uppercase tracking-wider">
            RFC 7807 • 500 Execution Error
          </span>
          <h1 className="font-display text-2xl font-bold text-white">System Error Encountered</h1>
          <p className="text-xs text-slate-400 leading-relaxed">
            {error.message || "An unexpected error occurred during client-side rendering."}
          </p>
          {error.digest && (
            <p className="font-mono text-[10px] text-slate-500">Digest: {error.digest}</p>
          )}
        </div>
        <Button onClick={reset} variant="primary" className="w-full gap-2">
          <RotateCcw className="h-4 w-4" /> Reset Scenario & Retry
        </Button>
      </div>
    </div>
  );
}
