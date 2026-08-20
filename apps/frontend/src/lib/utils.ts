import { type ClassValue, clsx } from "clsx";
import { twMerge } from "tailwind-merge";
import { ArchetypeEnum, ARCHETYPE_META } from "@/types";

export function cn(...inputs: ClassValue[]): string {
  return twMerge(clsx(inputs));
}

export function formatCurrency(amount: number, currency: string = "RM"): string {
  return `${currency} ${amount.toLocaleString("en-MY", {
    minimumFractionDigits: 0,
    maximumFractionDigits: 2,
  })}`;
}

export function formatPercent(value: number, decimals: number = 1): string {
  return `${value.toFixed(decimals)}%`;
}

export function formatLatency(ms: number): string {
  if (ms < 1000) {
    return `${Math.round(ms)}ms`;
  }
  return `${(ms / 1000).toFixed(2)}s`;
}

export function formatDate(dateStr: string): string {
  try {
    const d = new Date(dateStr);
    return d.toLocaleDateString("en-MY", {
      day: "numeric",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return dateStr;
  }
}

export function getArchetypeMeta(archetype: ArchetypeEnum | string) {
  const match = ARCHETYPE_META[archetype as ArchetypeEnum];
  if (match) return match;

  // Fallback if raw string doesn't match enum directly
  const found = Object.values(ARCHETYPE_META).find(
    (meta) => meta.name.toLowerCase() === archetype.toLowerCase() || meta.id === archetype.toLowerCase()
  );
  return found || ARCHETYPE_META[ArchetypeEnum.BALANCED_EXPLORER];
}
