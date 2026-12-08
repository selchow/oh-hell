import { isRedSuit, rankLabel, suitOf, suitSymbol, type SuitValue } from "@/game/cards";
import { cn } from "@/lib/utils";

interface PlayingCardProps {
  card: number;
  trumpSuit?: SuitValue;
  size?: "sm" | "md" | "lg";
  playable?: boolean;
  dimmed?: boolean;
  winner?: boolean;
  coachProb?: number | null;
  coachBest?: boolean;
  onClick?: () => void;
  className?: string;
}

const SIZE_CLASSES = {
  sm: "h-14 w-10 sm:h-16 sm:w-12 rounded-md text-xs",
  md: "h-18 w-13 sm:h-22 sm:w-16 rounded-lg text-xs sm:text-sm",
  lg: "h-22 w-15 sm:h-28 sm:w-20 rounded-lg sm:rounded-xl text-xs sm:text-sm",
};

export function PlayingCard({
  card,
  trumpSuit,
  size = "lg",
  playable = false,
  dimmed = false,
  winner = false,
  coachProb = null,
  coachBest = false,
  onClick,
  className,
}: PlayingCardProps) {
  const suit = suitOf(card);
  const red = isRedSuit(suit);
  const rank = rankLabel(card);
  const symbol = suitSymbol(suit);
  const isTrump = trumpSuit !== undefined && suit === trumpSuit;

  const pct = coachProb !== null ? Math.round(coachProb * 100) : null;

  return (
    <div className={cn("group relative flex flex-col items-center", className)}>
      {pct !== null && (
        <div
          className={cn(
            "mb-1.5 rounded-full px-2 py-0.5 text-[11px] font-bold tabular-nums shadow-sm transition-transform duration-150",
            playable && "group-hover:-translate-y-3",
            coachBest
              ? "bg-amber-400 text-amber-950 ring-2 ring-amber-300/60"
              : "bg-emerald-950/90 text-emerald-200 border border-emerald-400/25"
          )}
        >
          {pct}%
        </div>
      )}

      <button
        type="button"
        disabled={!playable && !onClick}
        onClick={onClick}
        aria-label={`${rank}${symbol}${isTrump ? " (Trump)" : ""}`}
        className={cn(
          "relative flex select-none flex-col justify-between border bg-[#fbfaf5] p-1.5 shadow-md transition-all duration-150",
          SIZE_CLASSES[size],
          red ? "text-rose-600" : "text-slate-900",
          isTrump ? "border-amber-400/90" : "border-slate-300/90",
          playable &&
            "cursor-pointer group-hover:-translate-y-3 group-hover:shadow-xl group-hover:ring-2 group-hover:ring-amber-300 active:translate-y-0",
          coachBest && playable && "ring-2 ring-amber-400 shadow-amber-500/25",
          winner && "ring-3 ring-amber-400 shadow-lg shadow-amber-400/30 scale-105",
          dimmed && "opacity-45 saturate-50 cursor-not-allowed",
          !playable && !onClick && "cursor-default"
        )}
      >
        {/* Top-left rank & suit */}
        <div className="flex flex-col items-center self-start leading-none">
          <span className="font-extrabold tracking-tight">{rank}</span>
          <span className={size === "sm" ? "text-xs" : "text-sm"}>{symbol}</span>
        </div>

        {/* Center suit pip */}
        <span
          className={cn(
            "pointer-events-none absolute inset-0 flex items-center justify-center leading-none opacity-90",
            size === "sm"
              ? "text-lg sm:text-xl"
              : size === "md"
                ? "text-2xl sm:text-3xl"
                : "text-2xl sm:text-4xl"
          )}
        >
          {symbol}
        </span>

        {/* Bottom-right inverted corner */}
        {size !== "sm" && (
          <div className="flex rotate-180 flex-col items-center self-end leading-none">
            <span className="font-extrabold tracking-tight">{rank}</span>
            <span className="text-xs sm:text-sm">{symbol}</span>
          </div>
        )}

        {/* Subtle trump dot */}
        {isTrump && (
          <span
            title="Trump suit"
            className="absolute right-1.5 top-1.5 h-2 w-2 rounded-full bg-amber-400 shadow-xs"
          />
        )}
      </button>
    </div>
  );
}

export function CardBack({ count, className }: { count: number; className?: string }) {
  return (
    <div
      className={cn(
        "relative flex h-12 w-9 items-center justify-center rounded-md border border-amber-300/35 bg-gradient-to-br from-emerald-800 via-emerald-900 to-emerald-950 shadow-md",
        className
      )}
    >
      <div className="inset-1 absolute rounded-sm border border-amber-400/25" />
      <span className="relative text-xs font-bold tabular-nums text-amber-200">{count}</span>
    </div>
  );
}
