"use client";

import * as React from "react";
import { Sparkles } from "lucide-react";

interface PromptSuggestionsProps {
  suggestions: string[];
  onSelect: (prompt: string) => void;
  disabled?: boolean;
}

export function PromptSuggestions({ suggestions, onSelect, disabled = false }: PromptSuggestionsProps) {
  if (!suggestions || suggestions.length === 0) return null;

  return (
    <div className="space-y-2">
      <div className="flex items-center gap-1.5 text-[11px] font-mono text-slate-400">
        <Sparkles className="h-3 w-3 text-cimb-red" />
        <span>Suggested Inquiries</span>
      </div>
      <div className="flex flex-wrap gap-2">
        {suggestions.map((sug, idx) => (
          <button
            key={idx}
            type="button"
            disabled={disabled}
            onClick={() => onSelect(sug)}
            className="rounded-lg border border-white/[0.08] bg-surface-elevated px-3 py-1.5 text-xs text-slate-300 transition-all hover:border-cimb-red/40 hover:bg-surface-accent hover:text-white text-left disabled:opacity-50"
          >
            {sug}
          </button>
        ))}
      </div>
    </div>
  );
}
