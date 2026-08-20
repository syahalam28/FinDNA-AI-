import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva(
  "inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold tracking-wide transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2",
  {
    variants: {
      variant: {
        default: "border-surface-accent bg-surface-elevated text-slate-200",
        cimb: "border-cimb-red/40 bg-cimb-red-subtle text-cimb-red",
        strategist: "border-amber-500/40 bg-amber-500/10 text-amber-400",
        preserver: "border-blue-500/40 bg-blue-500/10 text-blue-400",
        visionary: "border-emerald-500/40 bg-emerald-500/10 text-emerald-400",
        builder: "border-pink-500/40 bg-pink-500/10 text-pink-400",
        opportunist: "border-purple-500/40 bg-purple-500/10 text-purple-400",
        explorer: "border-cyan-500/40 bg-cyan-500/10 text-cyan-400",
        success: "border-emerald-500/40 bg-emerald-500/10 text-emerald-400",
        warning: "border-amber-500/40 bg-amber-500/10 text-amber-400",
        danger: "border-red-500/40 bg-red-500/10 text-red-400",
        info: "border-sky-500/40 bg-sky-500/10 text-sky-400",
      },
      size: {
        sm: "px-2 py-0.2 text-[10px]",
        md: "px-2.5 py-0.5 text-xs",
        lg: "px-3.5 py-1 text-sm font-bold uppercase tracking-wider",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "md",
    },
  }
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {}

export function Badge({ className, variant, size, ...props }: BadgeProps) {
  return <div className={cn(badgeVariants({ variant, size }), className)} {...props} />;
}
