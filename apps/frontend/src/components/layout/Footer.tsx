import Link from "next/link";
import { ShieldCheck, Lock, Award } from "lucide-react";

export function Footer() {
  return (
    <footer className="w-full border-t border-white/[0.08] bg-surface-primary/95 text-slate-400">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          {/* Brand Col */}
          <div className="md:col-span-2 space-y-3">
            <div className="flex items-center gap-2">
              <span className="font-display text-lg font-bold text-white">
                Fin<span className="text-cimb-red">DNA</span> AI
              </span>
              <span className="text-xs text-slate-500">| CIMB Group</span>
            </div>
            <p className="text-xs text-slate-400 leading-relaxed max-w-md">
              Enterprise gamified behavioral financial assessment platform. Combining Prospect
              Theory psychometrics, dynamic stress simulations, and multi-agent AI for tailored
              wealth profiling.
            </p>
            <div className="flex items-center gap-4 text-xs text-slate-500 pt-2">
              <span className="flex items-center gap-1">
                <ShieldCheck className="h-4 w-4 text-emerald-400" /> Bank-Grade Encryption
              </span>
              <span className="flex items-center gap-1">
                <Lock className="h-4 w-4 text-sky-400" /> PDPA & GDPR Compliant
              </span>
            </div>
          </div>

          {/* Quick Links */}
          <div className="space-y-3">
            <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
              Navigation
            </h4>
            <ul className="space-y-2 text-xs">
              <li>
                <Link href="/assessment" className="hover:text-cimb-red transition-colors">
                  Behavioral Assessment
                </Link>
              </li>
              <li>
                <Link href="/archetypes" className="hover:text-cimb-red transition-colors">
                  DNA Archetypes
                </Link>
              </li>
              <li>
                <Link href="/rm-dashboard" className="hover:text-cimb-red transition-colors">
                  RM Dashboard
                </Link>
              </li>
              <li>
                <Link href="/health" className="hover:text-cimb-red transition-colors">
                  System Diagnostics
                </Link>
              </li>
            </ul>
          </div>

          {/* Legal / Regulatory */}
          <div className="space-y-3">
            <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">
              Regulatory
            </h4>
            <p className="text-[11px] leading-relaxed text-slate-500">
              FinDNA AI is a decision-support assessment framework designed for CIMB Bank Berhad
              clients. Simulation returns are illustrative and do not constitute guaranteed investment
              advice.
            </p>
          </div>
        </div>

        <div className="mt-8 border-t border-white/[0.06] pt-6 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-500 gap-4">
          <p>© {new Date().getFullYear()} CIMB Bank Berhad. All rights reserved.</p>
          <div className="flex items-center gap-4">
            <span className="font-mono">v1.0.0</span>
            <span>•</span>
            <span>WCAG 2.1 AA Compliant</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
