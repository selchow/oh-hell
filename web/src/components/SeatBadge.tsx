import { Badge } from "@/components/ui/badge";
import { CardBack } from "@/components/PlayingCard";
import { cn } from "@/lib/utils";

interface SeatBadgeProps {
  name: string;
  isHuman?: boolean;
  isDealer: boolean;
  isActive: boolean;
  bid: number | null;
  tricksWon: number;
  cardsLeft: number;
  isRoundOver?: boolean;
  recentAction?: string | null;
  orientation?: "horizontal" | "vertical";
}

export function SeatBadge({
  name,
  isHuman = false,
  isDealer,
  isActive,
  bid,
  tricksWon,
  cardsLeft,
  isRoundOver = false,
  recentAction = null,
  orientation = "horizontal",
}: SeatBadgeProps) {
  const onTrack = bid !== null && tricksWon === bid;
  const busted = bid !== null && tricksWon > bid;

  return (
    <div className="relative flex flex-col items-center">
      {recentAction && (
        <div className="animate-card-enter pointer-events-none absolute -top-6 z-10 whitespace-nowrap rounded-full border border-amber-400/50 bg-[#081d16]/95 px-2.5 py-0.5 text-[11px] font-bold text-amber-200 shadow-md">
          {recentAction}
        </div>
      )}
      <div
        className={cn(
          "flex items-center gap-3 rounded-xl border px-3 py-2 backdrop-blur-md transition-all duration-200",
          orientation === "vertical" && "flex-col text-center gap-2 px-3 py-2.5",
          isActive
            ? "border-amber-400/80 bg-emerald-950/90 shadow-lg shadow-amber-500/15 ring-2 ring-amber-400/35"
            : "border-emerald-300/15 bg-[#081914]/80"
        )}
      >
        {!isHuman && <CardBack count={cardsLeft} />}

        <div className={cn("flex flex-col gap-1", orientation === "vertical" && "items-center")}>
          <div className="flex items-center gap-1.5">
            <span className="text-sm font-bold tracking-tight text-emerald-50">{name}</span>
            {isDealer && (
              <span
                title="Dealer"
                className="inline-flex h-5 w-5 items-center justify-center rounded-full bg-amber-400 text-[10px] font-black text-amber-950 shadow-xs"
              >
                D
              </span>
            )}
          </div>

          <div className="flex items-center gap-1.5 text-xs">
            {bid === null ? (
              <Badge variant="outline" className="px-2 py-0 text-[11px]">
                Waiting…
              </Badge>
            ) : (
              <Badge
                variant={
                  busted
                    ? "destructive"
                    : onTrack && isRoundOver
                      ? "success"
                      : onTrack
                        ? "default"
                        : "secondary"
                }
                className="px-2 py-0 text-[11px] tabular-nums"
              >
                Won {tricksWon} / Bid {bid}
              </Badge>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
