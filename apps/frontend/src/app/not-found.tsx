import Link from "next/link";
import { AlertCircle, ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/Button";

export default function NotFound() {
  return (
    <div className="min-h-[70vh] flex items-center justify-center px-4">
      <div className="max-w-md w-full text-center space-y-6 rounded-2xl border border-white/[0.08] bg-surface-card p-8 shadow-card">
        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-red-500/10 text-status-danger border border-red-500/20">
          <AlertCircle className="h-7 w-7" />
        </div>
        <div className="space-y-2">
          <span className="font-mono text-xs font-bold text-cimb-red uppercase tracking-wider">
            RFC 7807 • 404 Not Found
          </span>
          <h1 className="font-display text-2xl font-bold text-white">Resource Not Located</h1>
          <p className="text-xs text-slate-400 leading-relaxed">
            The mission stage, archetype profile, or telemetry session you requested could not be
            found in the FinDNA database.
          </p>
        </div>
        <Link href="/">
          <Button variant="secondary" className="w-full gap-2">
            <ArrowLeft className="h-4 w-4" /> Return to Command Center
          </Button>
        </Link>
      </div>
    </div>
  );
}
