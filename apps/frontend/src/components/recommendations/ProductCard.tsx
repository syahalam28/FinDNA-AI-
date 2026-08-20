"use client";

import * as React from "react";
import { ArrowUpRight, Check, CheckCircle2, ShieldCheck, Sparkles, TrendingUp } from "lucide-react";
import { Card } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { ProductRecommendation } from "@/types";
import { formatCurrency, formatPercent } from "@/lib/utils";

interface ProductCardProps {
  product: ProductRecommendation;
  onSelect?: (product: ProductRecommendation) => void;
}

export function ProductCard({ product, onSelect }: ProductCardProps) {
  const getCategoryVariant = (cat: string) => {
    switch (cat.toLowerCase()) {
      case "unit_trust":
        return "info";
      case "fixed_deposit":
        return "success";
      case "prs":
        return "builder";
      case "structured_product":
        return "opportunist";
      default:
        return "cimb";
    }
  };

  const matchPct = Math.round(product.suitability_match_pct ?? product.match_score ?? 88);

  return (
    <Card
      variant="interactive"
      className="p-6 space-y-5 flex flex-col justify-between hover:border-cimb-red/60 transition-all group relative overflow-hidden"
    >
      {/* Top Meta Bar */}
      <div className="space-y-3">
        <div className="flex items-center justify-between gap-2">
          <Badge variant={getCategoryVariant(product.category)} size="sm">
            {product.category.replace(/_/g, " ").toUpperCase()}
          </Badge>
          <div className="flex items-center gap-1.5 rounded-full bg-emerald-500/10 px-2.5 py-0.5 text-xs font-mono font-bold text-emerald-400 border border-emerald-500/20">
            <Sparkles className="h-3 w-3" />
            <span>{matchPct}% Match</span>
          </div>
        </div>

        {/* Product Title & Code */}
        <div className="space-y-1">
          <h4 className="font-display text-lg font-bold text-slate-100 group-hover:text-white transition-colors">
            {product.product_name}
          </h4>
          <p className="text-xs text-slate-400 font-mono">Code: {product.product_id}</p>
        </div>

        <p className="text-xs text-slate-300 leading-relaxed line-clamp-3">
          {product.description}
        </p>
      </div>

      {/* Financial Metrics Strip */}
      <div className="grid grid-cols-2 gap-3 rounded-xl bg-surface-elevated/70 p-3 border border-white/[0.05]">
        <div>
          <span className="text-[10px] uppercase font-mono text-slate-400 block">
            Target Return / Yield
          </span>
          <span className="font-display text-base font-bold text-emerald-400">
            {product.target_return_pct ? `${product.target_return_pct}% p.a.` : "3.85% - 7.20% p.a."}
          </span>
        </div>

        <div>
          <span className="text-[10px] uppercase font-mono text-slate-400 block">
            Min. Investment
          </span>
          <span className="font-display text-base font-bold text-slate-200">
            {formatCurrency(product.min_investment_myr ?? 1000)}
          </span>
        </div>
      </div>

      {/* AI Behavioral Suitability Note */}
      {product.suitability_reason && (
        <div className="space-y-1 rounded-lg border border-cimb-red/20 bg-cimb-red-subtle/40 p-2.5">
          <div className="flex items-center gap-1.5 text-[11px] font-bold text-cimb-red">
            <Sparkles className="h-3 w-3" />
            <span>AI Match Rationale</span>
          </div>
          <p className="text-[11px] text-slate-300 leading-relaxed italic">
            &ldquo;{product.suitability_reason}&rdquo;
          </p>
        </div>
      )}

      {/* Action CTA */}
      <div className="pt-2">
        <Button
          variant="primary"
          size="md"
          className="w-full justify-between"
          onClick={() => onSelect?.(product)}
        >
          <span>Explore Product</span>
          <ArrowUpRight className="h-4 w-4" />
        </Button>
      </div>
    </Card>
  );
}
