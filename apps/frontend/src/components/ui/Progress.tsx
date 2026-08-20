import * as React from "react";
import { cn } from "@/lib/utils";

export interface ProgressProps extends React.HTMLAttributes<HTMLDivElement> {
  value?: number;
  max?: number;
  segments?: number;
  activeSegment?: number;
  variant?: "cimb" | "default" | "success" | "warning";
}

export function Progress({
  value = 0,
  max = 100,
  segments,
  activeSegment,
  variant = "cimb",
  className,
  ...props
}: ProgressProps) {
  if (segments && segments > 1) {
    const current = activeSegment ?? 1;
    return (
      <div className={cn("flex w-full gap-2 items-center", className)} {...props}>
        {Array.from({ length: segments }).map((_, index) => {
          const step = index + 1;
          const isCompleted = step < current;
          const isCurrent = step === current;

          return (
            <div
              key={index}
              className={cn(
                "h-2 flex-1 rounded-full transition-all duration-300",
                isCompleted && "bg-cimb-red",
                isCurrent && "bg-cimb-red shadow-[0_0_12px_rgba(237,27,36,0.6)] animate-pulse",
                !isCompleted && !isCurrent && "bg-surface-accent"
              )}
            />
          );
        })}
      </div>
    );
  }

  const percentage = Math.min(100, Math.max(0, (value / max) * 100));

  return (
    <div
      className={cn(
        "relative h-2.5 w-full overflow-hidden rounded-full bg-surface-accent",
        className
      )}
      {...props}
    >
      <div
        className="h-full bg-cimb-red shadow-[0_0_10px_rgba(237,27,36,0.5)] transition-all duration-500 ease-out"
        style={{ width: `${percentage}%` }}
      />
    </div>
  );
}
