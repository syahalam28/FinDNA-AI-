"use client";

import * as React from "react";
import { cn } from "@/lib/utils";

export interface SliderProps {
  value: number;
  min: number;
  max: number;
  step?: number;
  onChange: (value: number) => void;
  label?: string;
  formatValue?: (val: number) => string;
  className?: string;
}

export function Slider({
  value,
  min,
  max,
  step = 1,
  onChange,
  label,
  formatValue,
  className,
}: SliderProps) {
  const percentage = Math.min(100, Math.max(0, ((value - min) / (max - min)) * 100));

  return (
    <div className={cn("w-full space-y-2", className)}>
      {(label || formatValue) && (
        <div className="flex justify-between items-center text-xs font-semibold uppercase tracking-wider text-slate-300">
          {label && <span>{label}</span>}
          {formatValue ? (
            <span className="font-mono text-cimb-red font-bold">{formatValue(value)}</span>
          ) : (
            <span className="font-mono text-slate-200">{value}</span>
          )}
        </div>
      )}

      <div className="relative flex items-center select-none touch-none w-full h-8">
        {/* Background Track */}
        <div className="w-full h-2 rounded-full bg-surface-accent overflow-hidden">
          {/* Active Fill Track */}
          <div
            className="h-full bg-cimb-red shadow-[0_0_10px_rgba(237,27,36,0.5)] transition-all duration-75"
            style={{ width: `${percentage}%` }}
          />
        </div>

        {/* Real Native Range Input over top with invisible track */}
        <input
          type="range"
          min={min}
          max={max}
          step={step}
          value={value}
          onChange={(e) => onChange(Number(e.target.value))}
          className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
        />

        {/* Visual Custom Thumb */}
        <div
          className="absolute top-1/2 -translate-y-1/2 -translate-x-1/2 w-5 h-5 rounded-full bg-white border-2 border-cimb-red shadow-[0_2px_8px_rgba(0,0,0,0.6)] pointer-events-none transition-transform hover:scale-110 active:scale-125"
          style={{ left: `${percentage}%` }}
        />
      </div>

      <div className="flex justify-between text-[11px] font-mono text-slate-500">
        <span>{formatValue ? formatValue(min) : min}</span>
        <span>{formatValue ? formatValue(max) : max}</span>
      </div>
    </div>
  );
}
