"use client";

import * as React from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Activity, Brain, Layers, Shield, Sparkles, UserCheck } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { cn } from "@/lib/utils";

export function Navbar() {
  const pathname = usePathname();

  const navItems = [
    { label: "Mission Arena", href: "/assessment", icon: Brain },
    { label: "Archetypes", href: "/archetypes", icon: Sparkles },
    { label: "Wealth Shelf", href: "/recommendations", icon: Layers },
    { label: "RM Portal", href: "/rm", icon: Shield },
    { label: "Health", href: "/health", icon: Activity },
  ];

  return (
    <header className="sticky top-0 z-40 w-full border-b border-white/[0.08] bg-surface-primary/85 backdrop-blur-md">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
        {/* Brand Emblem & Name */}
        <Link href="/" className="flex items-center gap-3 group">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cimb-red shadow-cimb-glow transition-transform group-hover:scale-105">
            <span className="font-display font-black text-white text-lg">C</span>
          </div>
          <div className="flex flex-col">
            <div className="flex items-center gap-2">
              <span className="font-display text-lg font-bold tracking-tight text-white">
                Fin<span className="text-cimb-red">DNA</span>
              </span>
              <Badge variant="cimb" size="sm">AI</Badge>
            </div>
            <span className="text-[10px] text-slate-400 font-medium hidden sm:inline-block">
              CIMB Wealth Intelligence
            </span>
          </div>
        </Link>

        {/* Navigation Links */}
        <nav className="hidden md:flex items-center gap-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = pathname === item.href || (item.href === "/rm" && pathname.startsWith("/rm"));
            return (
              <Link
                key={item.href}
                href={item.href}
                className={cn(
                  "flex items-center gap-2 rounded-lg px-3.5 py-2 text-xs font-semibold tracking-wide transition-colors",
                  isActive
                    ? "bg-white/[0.08] text-white border border-white/[0.1]"
                    : "text-slate-400 hover:bg-white/[0.04] hover:text-slate-200"
                )}
              >
                <Icon className={cn("h-4 w-4", isActive ? "text-cimb-red" : "text-slate-500")} />
                {item.label}
              </Link>
            );
          })}
        </nav>

        {/* Right Actions */}
        <div className="flex items-center gap-3">
          <div className="hidden lg:flex items-center gap-2 px-2.5 py-1 rounded-full border border-surface-accent bg-surface-card text-[11px] font-mono text-slate-400">
            <span className="h-2 w-2 rounded-full bg-status-success animate-pulse" />
            <span>AI Multi-Agent Active</span>
          </div>

          <Link href="/assessment">
            <Button variant="primary" size="sm">
              <Brain className="mr-1.5 h-3.5 w-3.5" />
              <span>Launch Arena</span>
            </Button>
          </Link>
        </div>
      </div>
    </header>
  );
}
