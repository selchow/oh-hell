import { Brain, Sparkles } from "lucide-react";
import type { BotPrediction } from "@/ai/onnxBot";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cardLabel } from "@/game/cards";
import type { Phase } from "@/game/engine";
import { cn } from "@/lib/utils";

interface CoachPanelProps {
  enabled: boolean;
  phase: Phase;
  isHumanTurn: boolean;
  prediction: BotPrediction | null;
}

export function CoachPanel({
  enabled,
  phase,
  isHumanTurn,
  prediction,
}: CoachPanelProps) {
  if (!enabled) {
    return (
      <Card className="border-dashed border-emerald-400/20 bg-[#091a14]/60">
        <CardContent className="flex items-center gap-3 p-4 text-xs text-emerald-300/70">
          <Sparkles className="h-4 w-4 shrink-0 text-amber-400/70" />
          <span>
            Enable <strong className="text-emerald-100">Coach Mode</strong> in the header to
            see live neural-network bid &amp; card probabilities on your turn.
          </span>
        </CardContent>
      </Card>
    );
  }

  const rows: { label: string; prob: number }[] = [];
  if (prediction) {
    if (phase === "bidding") {
      const sorted = [...prediction.bidProbs].sort((a, b) => b.prob - a.prob).slice(0, 5);
      for (const item of sorted) {
        rows.push({ label: `Bid ${item.bid}`, prob: item.prob });
      }
    } else if (phase === "playing") {
      for (const item of prediction.cardProbs.slice(0, 5)) {
        rows.push({ label: `Play ${cardLabel(item.card)}`, prob: item.prob });
      }
    }
  }

  return (
    <Card className="border-amber-400/30">
      <CardHeader className="pb-2.5">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-amber-200">
            <Brain className="h-4 w-4 text-amber-400" />
            Coach Mode
          </CardTitle>
          {prediction && (
            <Badge variant="secondary" className="text-[10px] tabular-nums">
              {prediction.latencyMs.toFixed(1)} ms
            </Badge>
          )}
        </div>
      </CardHeader>

      <CardContent className="space-y-2">
        {!isHumanTurn || !prediction || rows.length === 0 ? (
          <p className="text-xs text-emerald-300/65">
            {phase === "round_over"
              ? "Round complete — deal the next hand to inspect new probabilities."
              : "Waiting for your turn to evaluate legal actions…"}
          </p>
        ) : (
          rows.map((row, idx) => {
            const pct = Math.round(row.prob * 100);
            return (
              <div key={row.label} className="space-y-1">
                <div className="flex items-center justify-between text-xs">
                  <span
                    className={cn(
                      "font-semibold",
                      idx === 0 ? "text-amber-300" : "text-emerald-100/85"
                    )}
                  >
                    {idx === 0 ? "★ " : ""}
                    {row.label}
                  </span>
                  <span className="font-bold tabular-nums text-emerald-200">{pct}%</span>
                </div>
                <div className="h-1.5 w-full overflow-hidden rounded-full bg-emerald-950">
                  <div
                    className={cn(
                      "h-full rounded-full transition-all duration-300",
                      idx === 0 ? "bg-amber-400" : "bg-emerald-500/75"
                    )}
                    style={{ width: `${Math.max(pct, 2)}%` }}
                  />
                </div>
              </div>
            );
          })
        )}
      </CardContent>
    </Card>
  );
}
