import { ScrollText } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cn } from "@/lib/utils";

export interface TableLogEntry {
  readonly id: number;
  readonly text: string;
  readonly tone?: "normal" | "accent" | "trump";
}

export function TableLogPanel({ entries }: { entries: readonly TableLogEntry[] }) {
  return (
    <Card className="flex flex-col">
      <CardHeader className="pb-2">
        <CardTitle className="flex items-center gap-2 text-xs uppercase tracking-wider text-emerald-300/80">
          <ScrollText className="h-3.5 w-3.5 text-emerald-400" />
          Recent Table Activity
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-1">
        {entries.length === 0 ? (
          <p className="text-xs text-emerald-300/50">New round dealt…</p>
        ) : (
          <ul className="space-y-1 text-xs">
            {entries.map((entry, idx) => (
              <li
                key={entry.id}
                className={cn(
                  "rounded-md px-2 py-1 transition-opacity",
                  idx === 0
                    ? "bg-emerald-950/90 font-semibold text-emerald-50"
                    : "text-emerald-200/65",
                  entry.tone === "accent" && idx === 0 && "text-amber-300 bg-amber-400/10",
                  entry.tone === "trump" && idx === 0 && "text-amber-200 bg-amber-500/15"
                )}
              >
                {entry.text}
              </li>
            ))}
          </ul>
        )}
      </CardContent>
    </Card>
  );
}
