import * as React from "react";
import { cn } from "@/lib/utils";

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  error?: string;
  label?: string;
}

export const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ className, type, error, label, id, ...props }, ref) => {
    const inputId = id || (label ? label.toLowerCase().replace(/\s+/g, "-") : undefined);

    return (
      <div className="w-full space-y-1.5">
        {label && (
          <label
            htmlFor={inputId}
            className="block text-xs font-semibold uppercase tracking-wider text-slate-300"
          >
            {label}
          </label>
        )}
        <input
          id={inputId}
          type={type}
          className={cn(
            "flex h-11 w-full rounded-[10px] border border-surface-accent bg-surface-card px-4 py-2 text-sm text-slate-100 placeholder:text-slate-500 transition-all duration-200",
            "focus-visible:outline-none focus-visible:border-cimb-red focus-visible:ring-2 focus-visible:ring-cimb-red/25",
            "disabled:cursor-not-allowed disabled:opacity-50",
            error && "border-status-danger focus-visible:ring-status-danger/30",
            className
          )}
          ref={ref}
          {...props}
        />
        {error && <p className="text-xs text-status-danger font-medium mt-1">{error}</p>}
      </div>
    );
  }
);
Input.displayName = "Input";
