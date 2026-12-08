import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva(
  "inline-flex items-center gap-1 rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors",
  {
    variants: {
      variant: {
        default: "border-amber-400/30 bg-amber-400/15 text-amber-200",
        secondary: "border-emerald-400/20 bg-emerald-950/80 text-emerald-200",
        success: "border-emerald-400/40 bg-emerald-500/20 text-emerald-200",
        destructive: "border-rose-400/35 bg-rose-500/15 text-rose-200",
        outline: "border-emerald-400/25 text-emerald-200/80",
      },
    },
    defaultVariants: {
      variant: "default",
    },
  }
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLSpanElement>,
    VariantProps<typeof badgeVariants> {}

export function Badge({ className, variant, ...props }: BadgeProps) {
  return <span className={cn(badgeVariants({ variant }), className)} {...props} />;
}
