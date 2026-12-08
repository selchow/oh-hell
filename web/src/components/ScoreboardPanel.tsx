import { Trophy } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cn } from "@/lib/utils";

export interface CompletedRoundSummary {
  readonly roundNumber: number;
  readonly handSize: number;
  readonly bids: readonly number[];
  readonly tricksWon: readonly number[];
  readonly scores: readonly number[];
}

interface ScoreboardPanelProps {
  playerNames: readonly string[];
  totalScores: readonly number[];
  history: readonly CompletedRoundSummary[];
  currentRoundIndex: number;
  ladder: readonly number[];
}

export function ScoreboardPanel({
  playerNames,
  totalScores,
  history,
  currentRoundIndex,
  ladder,
}: ScoreboardPanelProps) {
  const topScore = Math.max(...totalScores);

  return (
    <Card className="flex flex-col">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2">
            <Trophy className="h-4 w-4 text-amber-400" />
            Ladder Scoreboard
          </CardTitle>
          <span className="text-xs font-medium text-emerald-300/75 tabular-nums">
            Round {Math.min(currentRoundIndex + 1, ladder.length)} / {ladder.length}
          </span>
        </div>
      </CardHeader>

      <CardContent className="space-y-3">
        {/* Standings summary */}
        <div className="grid grid-cols-2 gap-2">
          {playerNames.map((name, seat) => {
            const leading = totalScores[seat] === topScore && topScore > 0;
            return (
              <div
                key={name}
                className={cn(
                  "flex items-center justify-between rounded-lg border px-2.5 py-1.5 text-xs",
                  seat === 0
                    ? "border-amber-400/30 bg-amber-400/10"
                    : "border-emerald-400/15 bg-emerald-950/60"
                )}
              >
                <span className={cn("truncate font-semibold", leading && "text-amber-300")}>
                  {name}
                </span>
                <span className="ml-2 font-bold tabular-nums text-emerald-50">
                  {totalScores[seat]}
                </span>
              </div>
            );
          })}
        </div>

        {/* Round-by-round history */}
        <div className="max-h-56 overflow-y-auto rounded-lg border border-emerald-400/15 bg-[#06130f]/80">
          <table className="w-full text-left text-[11px]">
            <thead className="sticky top-0 bg-[#0b211a] text-emerald-300/75">
              <tr>
                <th className="px-2 py-1.5 font-semibold">Cards</th>
                {playerNames.map((name, idx) => (
                  <th key={name} className="px-1.5 py-1.5 text-right font-semibold">
                    {idx === 0 ? "You" : name.replace("Bot ", "")}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-emerald-400/10 tabular-nums">
              {history.length === 0 ? (
                <tr>
                  <td colSpan={5} className="px-2 py-4 text-center text-emerald-300/50">
                    Finish Round 1 (10 cards) to record scores
                  </td>
                </tr>
              ) : (
                history.map((row) => (
                  <tr key={row.roundNumber}>
                    <td className="px-2 py-1.5 font-semibold text-emerald-200/80">
                      {row.handSize}
                    </td>
                    {row.scores.map((pts, seat) => {
                      const made = pts > 0;
                      return (
                        <td
                          key={seat}
                          className={cn(
                            "px-1.5 py-1.5 text-right",
                            made ? "text-emerald-300 font-semibold" : "text-rose-300/60"
                          )}
                          title={`Bid ${row.bids[seat]}, Won ${row.tricksWon[seat]}`}
                        >
                          {made ? `+${pts}` : "0"}
                          <span className="ml-0.5 text-[10px] opacity-65">
                            ({row.tricksWon[seat]}/{row.bids[seat]})
                          </span>
                        </td>
                      );
                    })}
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </CardContent>
    </Card>
  );
}
