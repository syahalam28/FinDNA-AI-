import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { Loader2 } from "lucide-react";
import { cn } from "@/lib/utils";

const buttonVariants = cva(
  "inline-flex items-center justify-center whitespace-nowrap rounded-[10px] text-sm font-semibold transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white focus-visible:ring-offset-2 focus-visible:ring-offset-slate-900 disabled:pointer-events-none disabled:opacity-50 active:scale-[0.98]",
  {
    variants: {
      variant: {
        primary:
          "bg-cimb-red text-white shadow-cimb-glow hover:bg-cimb-red-hover active:bg-cimb-red-active",
        secondary:
          "bg-surface-elevated text-slate-100 border border-surface-accent hover:bg-surface-accent hover:text-white",
        outline:
          "border border-surface-accent bg-transparent text-slate-300 hover:bg-white/[0.06] hover:text-white",
        ghost:
          "bg-transparent text-slate-400 hover:bg-white/[0.06] hover:text-slate-100",
        danger:
          "bg-status-danger text-white shadow-lg shadow-red-500/30 hover:bg-red-600 active:bg-red-700",
        "danger-glow":
          "bg-status-danger text-white shadow-[0_0_20px_rgba(239,68,68,0.45)] hover:bg-red-600 animate-pulse",
      },
      size: {
        sm: "h-9 px-3 text-xs rounded-lg",
        md: "h-11 px-5 py-2 text-sm",
        lg: "h-13 px-8 text-base rounded-xl font-bold",
        icon: "h-10 w-10 p-0",
      },
    },
    defaultVariants: {
      variant: "primary",
      size: "md",
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {
  isLoading?: boolean;
}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, isLoading = false, children, disabled, ...props }, ref) => {
    return (
      <button
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        disabled={disabled || isLoading}
        {...props}
      >
        {isLoading && <Loader2 className="mr-2 h-4 w-4 animate-spin text-current" />}
        {children}
      </button>
    );
  }
);
Button.displayName = "Button";
