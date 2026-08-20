"use client";

import * as React from "react";
import { Info, Layers, Sparkles } from "lucide-react";
import { ProductCard } from "./ProductCard";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { ProductRecommendation } from "@/types";

interface ProductShelfProps {
  products: ProductRecommendation[];
  archetype?: string;
  onSelectProduct?: (product: ProductRecommendation) => void;
}

export function ProductShelf({ products, archetype, onSelectProduct }: ProductShelfProps) {
  const [selectedCategory, setSelectedCategory] = React.useState<string>("all");

  const categories = React.useMemo(() => {
    const cats = new Set(products.map((p) => p.category.toLowerCase()));
    return ["all", ...Array.from(cats)];
  }, [products]);

  const filteredProducts = React.useMemo(() => {
    if (selectedCategory === "all") return products;
    return products.filter((p) => p.category.toLowerCase() === selectedCategory);
  }, [products, selectedCategory]);

  return (
    <div className="space-y-6">
      {/* Header & Category Tabs */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/[0.08] pb-4">
        <div className="space-y-1">
          <div className="flex items-center gap-2">
            <Sparkles className="h-4 w-4 text-cimb-red" />
            <h3 className="font-display text-xl font-bold text-slate-100">
              Tailored CIMB Wealth Shelf
            </h3>
            {archetype && (
              <Badge variant="cimb" size="sm">
                Optimized for {archetype}
              </Badge>
            )}
          </div>
          <p className="text-xs text-slate-400">
            Algorithmic suitability ranking aligned with your psychometric risk tier and loss aversion threshold.
          </p>
        </div>

        {/* Category Pills */}
        <div className="flex flex-wrap items-center gap-2">
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold uppercase tracking-wider transition-colors ${
                selectedCategory === cat
                  ? "bg-cimb-red text-white shadow-cimb-glow"
                  : "bg-surface-elevated text-slate-400 hover:bg-surface-accent hover:text-slate-200"
              }`}
            >
              {cat.replace(/_/g, " ")}
            </button>
          ))}
        </div>
      </div>

      {/* Product Grid */}
      {filteredProducts.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredProducts.map((prod) => (
            <ProductCard
              key={prod.product_id}
              product={prod}
              onSelect={onSelectProduct}
            />
          ))}
        </div>
      ) : (
        <div className="rounded-2xl border border-white/[0.08] bg-surface-card p-12 text-center space-y-3">
          <Layers className="mx-auto h-8 w-8 text-slate-500" />
          <h4 className="text-sm font-bold text-slate-200">No products found</h4>
          <p className="text-xs text-slate-400">
            No products match the selected category filter. Try selecting &apos;All&apos;.
          </p>
        </div>
      )}

      {/* BNM Regulatory Compliance Note */}
      <div className="flex items-start gap-3 rounded-xl border border-white/[0.06] bg-surface-elevated/40 p-4 text-[11px] text-slate-400">
        <Info className="h-4 w-4 text-slate-400 shrink-0 mt-0.5" />
        <p className="leading-relaxed">
          <strong className="text-slate-300">Bank Negara Malaysia (BNM) & SC Disclosure:</strong>{" "}
          FinDNA AI suitability match scores are generated algorithmically to assist your wealth discovery journey. Past performance is no guarantee of future returns. Investments are subject to market risks, including the possible loss of principal amount invested. Consult your licensed CIMB Relationship Manager before making final allocation commitments.
        </p>
      </div>
    </div>
  );
}
