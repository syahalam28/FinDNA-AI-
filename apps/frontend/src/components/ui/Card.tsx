import * as React from "react";
import { cn } from "@/lib/utils";

export interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  variant?: "default" | "elevated" | "cimb" | "interactive" | "glass";
  interactive?: boolean;
  glass?: boolean;
}

export const Card = React.forwardRef<HTMLDivElement, CardProps>(
  ({ className, variant = "default", interactive = false, glass = false, ...props }, ref) => {
    const variantStyles = {
      default: "bg-surface-card border-white/[0.08]",
      elevated: "bg-surface-elevated border-white/[0.08] shadow-lg",
      cimb: "bg-surface-card border-cimb-red/30 shadow-cimb-glow",
      interactive:
        "bg-surface-card border-white/[0.08] cursor-pointer hover:-translate-y-1 hover:border-cimb-red/40 hover:shadow-cimb-glow",
      glass: "bg-surface-glass backdrop-blur-md border-white/[0.08]",
    };

    const isInteractive = interactive || variant === "interactive";
    const isGlass = glass || variant === "glass";

    return (
      <div
        ref={ref}
        className={cn(
          "rounded-2xl border transition-all duration-300 shadow-card",
          variantStyles[variant] || variantStyles.default,
          isGlass && "bg-surface-glass backdrop-blur-md",
          isInteractive &&
            "cursor-pointer hover:-translate-y-1 hover:border-cimb-red/40 hover:shadow-cimb-glow",
          className
        )}
        {...props}
      />
    );
  }
);
Card.displayName = "Card";

export const CardHeader = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn("flex flex-col space-y-1.5 p-6", className)}
    {...props}
  />
));
CardHeader.displayName = "CardHeader";

export const CardTitle = React.forwardRef<
  HTMLHeadingElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h3
    ref={ref}
    className={cn(
      "font-display text-xl font-bold tracking-tight text-slate-100",
      className
    )}
    {...props}
  />
));
CardTitle.displayName = "CardTitle";

export const CardDescription = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <p
    ref={ref}
    className={cn("text-sm text-slate-400 leading-relaxed", className)}
    {...props}
  />
));
CardDescription.displayName = "CardDescription";

export const CardContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div ref={ref} className={cn("p-6 pt-0", className)} {...props} />
));
CardContent.displayName = "CardContent";

export const CardFooter = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn("flex items-center p-6 pt-0", className)}
    {...props}
  />
));
CardFooter.displayName = "CardFooter";
