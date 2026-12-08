import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  BookOpen,
  Cpu,
  Flame,
  RotateCcw,
  Sparkles,
  Trophy,
  X,
  Zap,
} from "lucide-react";
import { loadOhHellModel, predictForState, type BotPrediction } from "@/ai/onnxBot";
import { CoachPanel } from "@/components/CoachPanel";
import { PlayingCard } from "@/components/PlayingCard";
import { ScoreboardPanel, type CompletedRoundSummary } from "@/components/ScoreboardPanel";
import { SeatBadge } from "@/components/SeatBadge";
import { TableLogPanel, type TableLogEntry } from "@/components/TableLogPanel";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Switch } from "@/components/ui/switch";
import {
  cardLabel,
  isRedSuit,
  sortHandForDisplay,
  SUIT_NAMES,
  suitOf,
  suitSymbol,
} from "@/game/cards";
import { BID_ACTION_OFFSET } from "@/game/encoding";
import {
  type CompletedTrick,
  dealRound,
  DEFAULT_LADDER,
  getLegalBids,
  getLegalCards,
  NUM_PLAYERS,
  placeBid,
  playCard,
} from "@/game/engine";
import { cn } from "@/lib/utils";

const PLAYER_NAMES = ["You", "Bot West", "Bot North", "Bot East"] as const;

type ModelStatus = "loading" | "ready" | "error";

function createInitialMatch() {
  const startingDealer = Math.floor(Math.random() * NUM_PLAYERS);
  return {
    roundIndex: 0,
    dealer: startingDealer,
    round: dealRound(DEFAULT_LADDER[0], startingDealer),
    totalScores: [0, 0, 0, 0] as number[],
    history: [] as CompletedRoundSummary[],
    matchOver: false,
  };
}

export default function App() {
  const [match, setMatch] = useState(createInitialMatch);
  const [resolvingTrick, setResolvingTrick] = useState<CompletedTrick | null>(null);
  const [modelStatus, setModelStatus] = useState<ModelStatus>("loading");
  const [modelError, setModelError] = useState<string | null>(null);
  const [lastInferenceMs, setLastInferenceMs] = useState<number | null>(null);
  const [coachEnabled, setCoachEnabled] = useState<boolean>(true);
  const [coachPrediction, setCoachPrediction] = useState<BotPrediction | null>(null);
  const [fastMode, setFastMode] = useState<boolean>(false);
  const [showRules, setShowRules] = useState<boolean>(false);
  const [tableLog, setTableLog] = useState<TableLogEntry[]>([]);
  const [seatCallout, setSeatCallout] = useState<{ seat: number; text: string } | null>(null);
  const logIdRef = useRef(1);

  const pushLog = useCallback((text: string, tone: TableLogEntry["tone"] = "normal") => {
    const id = logIdRef.current++;
    setTableLog((prev) => [{ id, text, tone }, ...prev].slice(0, 6));
  }, []);

  const flashSeatCallout = useCallback((seat: number, text: string) => {
    setSeatCallout({ seat, text });
  }, []);

  const { round } = match;
  const isHumanTurn =
    resolvingTrick === null &&
    round.phase !== "round_over" &&
    round.currentPlayer === 0;

  // Load the ONNX neural network once on startup
  useEffect(() => {
    let active = true;
    loadOhHellModel()
      .then(() => {
        if (active) setModelStatus("ready");
      })
      .catch((err: unknown) => {
        if (active) {
          setModelStatus("error");
          setModelError(err instanceof Error ? err.message : String(err));
        }
      });
    return () => {
      active = false;
    };
  }, []);

  // Auto-fade per-seat callout badge cleanly
  useEffect(() => {
    if (!seatCallout) return;
    const timer = window.setTimeout(
      () => setSeatCallout(null),
      fastMode ? 700 : 1400
    );
    return () => window.clearTimeout(timer);
  }, [seatCallout, fastMode]);

  // Clear trick-resolution pause automatically so players can read who won
  useEffect(() => {
    if (!resolvingTrick) return;
    const delay = fastMode ? 750 : 2200;
    const timer = window.setTimeout(() => {
      setResolvingTrick(null);
    }, delay);
    return () => window.clearTimeout(timer);
  }, [resolvingTrick, fastMode]);

  // Run Coach Mode inference whenever it is the human's turn
  useEffect(() => {
    if (!coachEnabled || modelStatus !== "ready" || !isHumanTurn) {
      setCoachPrediction(null);
      return;
    }

    let cancelled = false;
    predictForState(round, 0)
      .then((pred) => {
        if (!cancelled) {
          setCoachPrediction(pred);
          setLastInferenceMs(pred.latencyMs);
        }
      })
      .catch(() => {
        if (!cancelled) setCoachPrediction(null);
      });

    return () => {
      cancelled = true;
    };
  }, [coachEnabled, modelStatus, isHumanTurn, round]);

  // Drive AI bot turns automatically using ONNX Runtime Web
  useEffect(() => {
    if (
      modelStatus !== "ready" ||
      resolvingTrick !== null ||
      round.phase === "round_over" ||
      round.currentPlayer === null ||
      round.currentPlayer === 0
    ) {
      return;
    }

    let cancelled = false;
    const seat = round.currentPlayer;
    const isOpeningLead =
      round.phase === "playing" &&
      round.completedTricks.length === 0 &&
      round.currentTrick.length === 0;
    const delay =
      round.phase === "bidding"
        ? fastMode
          ? 280
          : 1000
        : isOpeningLead
          ? fastMode
            ? 350
            : 1250
          : fastMode
            ? 280
            : 950;

    const timer = window.setTimeout(async () => {
      try {
        const pred = await predictForState(round, seat);
        if (cancelled) return;
        setLastInferenceMs(pred.latencyMs);

        if (round.phase === "bidding") {
          const chosenBid = pred.bestAction - BID_ACTION_OFFSET;
          const actorName = PLAYER_NAMES[seat];
          flashSeatCallout(seat, `Bid ${chosenBid}`);
          pushLog(`${actorName} bid ${chosenBid}`);
          setMatch((prev) => {
            if (prev.round !== round) return prev;
            return { ...prev, round: placeBid(prev.round, chosenBid) };
          });
        } else {
          const chosenCard = pred.bestAction;
          const actorName = PLAYER_NAMES[seat];
          const brokeTrumpNow =
            !round.trumpBroken && suitOf(chosenCard) === round.trumpSuit;
          const result = playCard(round, chosenCard);

          if (brokeTrumpNow) {
            flashSeatCallout(seat, `Broke trump (${cardLabel(chosenCard)})!`);
            pushLog(
              `${actorName} broke trump with ${cardLabel(chosenCard)}!`,
              "trump"
            );
          } else {
            const verb = round.currentTrick.length === 0 ? "led" : "played";
            pushLog(`${actorName} ${verb} ${cardLabel(chosenCard)}`);
          }

          if (result.completedTrick) {
            const winSeat = result.completedTrick.winner;
            const winPlay = result.completedTrick.plays.find(([s]) => s === winSeat);
            const winCard = winPlay ? cardLabel(winPlay[1]) : "";
            const trickNum = result.nextState.completedTricks.length;
            pushLog(
              `${PLAYER_NAMES[winSeat]} won Trick ${trickNum} with ${winCard}`,
              "accent"
            );
            setResolvingTrick(result.completedTrick);
          }

          setMatch((prev) => {
            if (prev.round !== round) return prev;
            return { ...prev, round: result.nextState };
          });
        }
      } catch (err) {
        console.error("Bot inference failed:", err);
      }
    }, delay);

    return () => {
      cancelled = true;
      window.clearTimeout(timer);
    };
  }, [modelStatus, resolvingTrick, round, fastMode, flashSeatCallout, pushLog]);

  const handleHumanBid = useCallback(
    (bid: number) => {
      if (!isHumanTurn || round.phase !== "bidding") return;
      pushLog(`You bid ${bid}`, "accent");
      setMatch((prev) => ({
        ...prev,
        round: placeBid(prev.round, bid),
      }));
    },
    [isHumanTurn, round.phase, pushLog]
  );

  const handleHumanPlayCard = useCallback(
    (card: number) => {
      if (!isHumanTurn || round.phase !== "playing") return;
      const brokeTrumpNow = !round.trumpBroken && suitOf(card) === round.trumpSuit;
      const verb = round.currentTrick.length === 0 ? "led" : "played";
      const result = playCard(round, card);

      if (brokeTrumpNow) {
        pushLog(`You broke trump with ${cardLabel(card)}!`, "trump");
      } else {
        pushLog(`You ${verb} ${cardLabel(card)}`);
      }

      if (result.completedTrick) {
        const winSeat = result.completedTrick.winner;
        const winPlay = result.completedTrick.plays.find(([s]) => s === winSeat);
        const winCard = winPlay ? cardLabel(winPlay[1]) : "";
        const trickNum = result.nextState.completedTricks.length;
        pushLog(
          `${PLAYER_NAMES[winSeat]} won Trick ${trickNum} with ${winCard}`,
          "accent"
        );
        setResolvingTrick(result.completedTrick);
      }

      setMatch((prev) => ({ ...prev, round: result.nextState }));
    },
    [isHumanTurn, round, pushLog]
  );

  const handleAdvanceRound = useCallback(() => {
    setMatch((prev) => {
      if (prev.round.phase !== "round_over" || !prev.round.roundScores) return prev;

      const scores = prev.round.roundScores;
      const nextTotals = prev.totalScores.map((s, idx) => s + scores[idx]);
      const summary: CompletedRoundSummary = {
        roundNumber: prev.roundIndex + 1,
        handSize: prev.round.handSize,
        bids: prev.round.bids.map((b) => b ?? 0),
        tricksWon: [...prev.round.tricksWon],
        scores: [...scores],
      };

      const nextIndex = prev.roundIndex + 1;
      if (nextIndex >= DEFAULT_LADDER.length) {
        return {
          ...prev,
          totalScores: nextTotals,
          history: [...prev.history, summary],
          matchOver: true,
        };
      }

      const nextDealer = (prev.dealer + 1) % NUM_PLAYERS;
      return {
        roundIndex: nextIndex,
        dealer: nextDealer,
        round: dealRound(DEFAULT_LADDER[nextIndex], nextDealer),
        totalScores: nextTotals,
        history: [...prev.history, summary],
        matchOver: false,
      };
    });
    setResolvingTrick(null);
    setSeatCallout(null);
    setTableLog([]);
  }, []);

  const handleNewMatch = useCallback(() => {
    setResolvingTrick(null);
    setSeatCallout(null);
    setCoachPrediction(null);
    setTableLog([]);
    setMatch(createInitialMatch());
  }, []);

  // Derived UI state
  const legalBids = useMemo(
    () => (isHumanTurn && round.phase === "bidding" ? getLegalBids(round, 0) : []),
    [isHumanTurn, round]
  );
  const legalCardsSet = useMemo(
    () =>
      new Set(
        isHumanTurn && round.phase === "playing" ? getLegalCards(round, 0) : []
      ),
    [isHumanTurn, round]
  );
  const sortedHumanHand = useMemo(
    () => sortHandForDisplay(round.hands[0], round.trumpSuit),
    [round.hands, round.trumpSuit]
  );

  const displayedTrick = resolvingTrick ? resolvingTrick.plays : round.currentTrick;
  const trickBySeat = useMemo(() => {
    const map = new Map<number, number>();
    for (const [seat, card] of displayedTrick) {
      map.set(seat, card);
    }
    return map;
  }, [displayedTrick]);

  // Helpful rule hint when some cards are locked
  const playRuleHint = useMemo(() => {
    if (!isHumanTurn || round.phase !== "playing") return null;
    if (legalCardsSet.size === round.hands[0].length) return null;
    if (round.leadSuit !== null) {
      return `Must follow ${SUIT_NAMES[round.leadSuit]} (${suitSymbol(round.leadSuit)})`;
    }
    if (!round.trumpBroken) {
      return `Cannot lead ${SUIT_NAMES[round.trumpSuit]} until trump is broken`;
    }
    return null;
  }, [isHumanTurn, round, legalCardsSet]);

  const statusText = useMemo(() => {
    if (modelStatus === "loading") return "Loading ONNX neural network…";
    if (modelStatus === "error") return `Model failed to load: ${modelError}`;
    if (resolvingTrick) {
      const winnerName = PLAYER_NAMES[resolvingTrick.winner];
      const winPlay = resolvingTrick.plays.find(([s]) => s === resolvingTrick.winner);
      const winCard = winPlay ? cardLabel(winPlay[1]) : "";
      return resolvingTrick.winner === 0
        ? `You win the trick with ${winCard}! (click felt to continue)`
        : `${winnerName} wins with ${winCard} (click felt to continue)`;
    }
    if (round.phase === "round_over") {
      return match.matchOver ? "Match complete!" : "Round complete";
    }
    if (round.currentPlayer === 0) {
      return round.phase === "bidding" ? "Your turn — place your bid" : "Your turn — play a card";
    }
    const actor = round.currentPlayer !== null ? PLAYER_NAMES[round.currentPlayer] : "";
    return round.phase === "bidding" ? `${actor} is bidding…` : `${actor} is thinking…`;
  }, [modelStatus, modelError, resolvingTrick, round, match.matchOver]);

  // Display running totals including the just-finished round if not yet committed
  const displayTotals = useMemo(() => {
    if (round.phase === "round_over" && !match.matchOver && round.roundScores) {
      return match.totalScores.map((s, idx) => s + round.roundScores![idx]);
    }
    return match.totalScores;
  }, [match.totalScores, match.matchOver, round]);

  const matchWinners = useMemo(() => {
    if (!match.matchOver) return [];
    const top = Math.max(...match.totalScores);
    return match.totalScores
      .map((score, seat) => (score === top ? PLAYER_NAMES[seat] : null))
      .filter((name): name is (typeof PLAYER_NAMES)[number] => name !== null);
  }, [match.matchOver, match.totalScores]);

  return (
    <div className="flex min-h-screen flex-col bg-[#071410] text-emerald-50">
      {/* Top Navigation Bar */}
      <header className="sticky top-0 z-20 border-b border-emerald-400/15 bg-[#071410]/95 backdrop-blur-md">
        <div className="mx-auto flex max-w-7xl flex-col gap-2 px-3 py-2 sm:flex-row sm:items-center sm:justify-between sm:px-4 sm:py-3">
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-2.5">
              <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-amber-400 text-base font-black text-amber-950 shadow-sm sm:h-9 sm:w-9 sm:text-lg">
                ♠
              </div>
              <div>
                <div className="flex items-center gap-1.5 sm:gap-2">
                  <h1 className="text-sm font-extrabold tracking-tight text-emerald-50 sm:text-base">
                    Oh Hell
                  </h1>
                  <Badge
                    variant={
                      modelStatus === "ready"
                        ? "success"
                        : modelStatus === "error"
                          ? "destructive"
                          : "secondary"
                    }
                    className="px-2 py-0 text-[10px] sm:text-[11px]"
                  >
                    <Cpu className="h-3 w-3" />
                    {modelStatus === "ready"
                      ? `ONNX${lastInferenceMs !== null ? ` · ${lastInferenceMs.toFixed(1)}ms` : ""}`
                      : modelStatus === "loading"
                        ? "Loading…"
                        : "Error"}
                  </Badge>
                </div>
                <p className="text-[11px] text-emerald-300/70">
                  R{match.roundIndex + 1}/{DEFAULT_LADDER.length} ·{" "}
                  <strong className="text-emerald-100">{round.handSize} cards</strong>
                  <span className="hidden sm:inline"> · 100% browser inference</span>
                </p>
              </div>
            </div>

            {/* Mobile quick actions on Row 1 right */}
            <div className="flex items-center gap-1 sm:hidden">
              <Button
                variant="ghost"
                size="icon"
                className="h-8 w-8"
                onClick={() => setShowRules(true)}
                aria-label="Rules"
              >
                <BookOpen className="h-4 w-4" />
              </Button>
              <Button
                variant="secondary"
                size="icon"
                className="h-8 w-8"
                onClick={handleNewMatch}
                aria-label="New Match"
              >
                <RotateCcw className="h-4 w-4" />
              </Button>
            </div>
          </div>

          <div className="flex items-center justify-between gap-2 sm:justify-end sm:gap-3">
            <label
              htmlFor="coach-toggle"
              className="flex cursor-pointer items-center gap-2 rounded-lg border border-emerald-400/20 bg-emerald-950/60 px-2.5 py-1 text-xs font-semibold text-emerald-100 sm:px-3 sm:py-1.5"
            >
              <Sparkles className="h-3.5 w-3.5 text-amber-400" />
              Coach
              <span className="hidden sm:inline">Mode</span>
              <Switch
                id="coach-toggle"
                checked={coachEnabled}
                onCheckedChange={setCoachEnabled}
              />
            </label>

            <Button
              variant={fastMode ? "default" : "secondary"}
              size="sm"
              className="h-7 px-2.5 text-xs sm:h-8 sm:px-3"
              onClick={() => setFastMode((v) => !v)}
              title="Toggle fast bot pacing"
            >
              <Zap className="h-3.5 w-3.5" />
              {fastMode ? "Fast" : "Normal"}
            </Button>

            <Button
              variant="ghost"
              size="sm"
              className="hidden sm:inline-flex"
              onClick={() => setShowRules(true)}
            >
              <BookOpen className="h-3.5 w-3.5" />
              Rules
            </Button>

            <Button
              variant="secondary"
              size="sm"
              className="hidden sm:inline-flex"
              onClick={handleNewMatch}
            >
              <RotateCcw className="h-3.5 w-3.5" />
              New Match
            </Button>
          </div>
        </div>
      </header>

      {/* Main Content: Table Arena + Sidebar */}
      <main className="mx-auto grid w-full max-w-7xl flex-1 grid-cols-1 gap-3 p-2.5 sm:gap-5 sm:p-4 lg:grid-cols-[1fr_300px]">
        {/* Left: Interactive Emerald Card Table */}
        <section className="flex flex-col gap-2.5 sm:gap-3">
          <div
            onClick={() => {
              if (resolvingTrick) setResolvingTrick(null);
            }}
            className={cn(
              "felt-surface relative flex min-h-[300px] flex-1 flex-col justify-between overflow-hidden rounded-2xl border border-emerald-400/20 p-3 sm:min-h-[430px] sm:rounded-3xl sm:p-5",
              resolvingTrick && "cursor-pointer"
            )}
          >
            {/* Mobile Top Info Row (non-overlapping): Trick Left | Trump Right */}
            <div className="mb-2 flex items-center justify-between gap-2 sm:hidden">
              <div className="rounded-lg border border-emerald-400/20 bg-[#071913]/85 px-2.5 py-1 text-[11px] backdrop-blur-md">
                <span className="text-emerald-300/70">Trick </span>
                <strong className="tabular-nums text-emerald-50">
                  {Math.min(
                    resolvingTrick
                      ? round.completedTricks.length
                      : round.completedTricks.length + 1,
                    round.handSize
                  )}
                </strong>
                <span className="text-emerald-300/70">/{round.handSize}</span>
                {round.leadSuit !== null && (
                  <span className="ml-1.5 border-l border-emerald-400/20 pl-1.5">
                    <strong
                      className={
                        isRedSuit(round.leadSuit) ? "text-rose-400" : "text-emerald-50"
                      }
                    >
                      {suitSymbol(round.leadSuit)}
                    </strong>
                  </span>
                )}
              </div>

              <div className="flex items-center gap-1.5 rounded-lg border border-amber-400/30 bg-[#071913]/85 px-2.5 py-1 text-[11px] backdrop-blur-md">
                <span className="font-bold uppercase tracking-wide text-amber-300/80">
                  Trump
                </span>
                <span
                  className={cn(
                    "font-extrabold",
                    isRedSuit(round.trumpSuit) ? "text-rose-400" : "text-emerald-50"
                  )}
                >
                  {cardLabel(round.trumpCard)}
                </span>
                {round.trumpBroken && (
                  <Flame className="h-3 w-3 text-amber-300" aria-label="Trump broken" />
                )}
              </div>
            </div>

            {/* Mobile 3-Opponent Strip (West | North | East) — zero clipping */}
            <div className="mb-2 grid grid-cols-3 gap-1.5 pt-2 sm:hidden">
              <SeatBadge
                compact
                name={PLAYER_NAMES[1]}
                isDealer={round.dealer === 1}
                isActive={resolvingTrick === null && round.currentPlayer === 1}
                bid={round.bids[1]}
                tricksWon={round.tricksWon[1]}
                cardsLeft={round.hands[1].length}
                isRoundOver={round.phase === "round_over"}
                recentAction={seatCallout?.seat === 1 ? seatCallout.text : null}
              />
              <SeatBadge
                compact
                name={PLAYER_NAMES[2]}
                isDealer={round.dealer === 2}
                isActive={resolvingTrick === null && round.currentPlayer === 2}
                bid={round.bids[2]}
                tricksWon={round.tricksWon[2]}
                cardsLeft={round.hands[2].length}
                isRoundOver={round.phase === "round_over"}
                recentAction={seatCallout?.seat === 2 ? seatCallout.text : null}
              />
              <SeatBadge
                compact
                name={PLAYER_NAMES[3]}
                isDealer={round.dealer === 3}
                isActive={resolvingTrick === null && round.currentPlayer === 3}
                bid={round.bids[3]}
                tricksWon={round.tricksWon[3]}
                cardsLeft={round.hands[3].length}
                isRoundOver={round.phase === "round_over"}
                recentAction={seatCallout?.seat === 3 ? seatCallout.text : null}
              />
            </div>

            {/* Desktop Top-Right Flipped Trump Card Indicator */}
            <div className="absolute right-6 top-5 z-10 hidden flex-col items-end gap-1.5 sm:flex">
              <div className="flex items-center gap-2.5 rounded-xl border border-amber-400/25 bg-[#071913]/85 px-2.5 py-2 backdrop-blur-md">
                <div className="text-right">
                  <div className="text-[10px] font-bold uppercase tracking-wider text-amber-300/80">
                    Trump
                  </div>
                  <div
                    className={cn(
                      "text-sm font-extrabold",
                      isRedSuit(round.trumpSuit) ? "text-rose-400" : "text-emerald-50"
                    )}
                  >
                    {SUIT_NAMES[round.trumpSuit]} {suitSymbol(round.trumpSuit)}
                  </div>
                  <div className="mt-0.5 flex items-center justify-end gap-1 text-[10px]">
                    {round.trumpBroken ? (
                      <span className="inline-flex items-center gap-0.5 font-semibold text-amber-300">
                        <Flame className="h-3 w-3" /> Broken
                      </span>
                    ) : (
                      <span className="text-emerald-300/65">Unbroken</span>
                    )}
                  </div>
                </div>
                <PlayingCard card={round.trumpCard} trumpSuit={round.trumpSuit} size="sm" />
              </div>
            </div>

            {/* Desktop Top-Left Trick Progress Pill */}
            <div className="absolute left-6 top-5 z-10 hidden sm:block">
              <div className="rounded-xl border border-emerald-400/20 bg-[#071913]/80 px-3 py-1.5 text-xs backdrop-blur-md">
                <span className="text-emerald-300/70">Trick </span>
                <strong className="tabular-nums text-emerald-50">
                  {Math.min(
                    resolvingTrick
                      ? round.completedTricks.length
                      : round.completedTricks.length + 1,
                    round.handSize
                  )}
                </strong>
                <span className="text-emerald-300/70"> / {round.handSize}</span>
                {round.leadSuit !== null && (
                  <span className="ml-2 border-l border-emerald-400/20 pl-2 text-emerald-200">
                    Led{" "}
                    <strong
                      className={
                        isRedSuit(round.leadSuit) ? "text-rose-400" : "text-emerald-50"
                      }
                    >
                      {suitSymbol(round.leadSuit)}
                    </strong>
                  </span>
                )}
              </div>
            </div>

            {/* Desktop Top Seat: Bot North (Seat 2) */}
            <div className="hidden justify-center pt-5 sm:flex">
              <SeatBadge
                name={PLAYER_NAMES[2]}
                isDealer={round.dealer === 2}
                isActive={resolvingTrick === null && round.currentPlayer === 2}
                bid={round.bids[2]}
                tricksWon={round.tricksWon[2]}
                cardsLeft={round.hands[2].length}
                isRoundOver={round.phase === "round_over"}
                recentAction={seatCallout?.seat === 2 ? seatCallout.text : null}
              />
            </div>

            {/* Middle Row: Desktop Bot West | Center Trick Diamond | Desktop Bot East */}
            <div className="my-1 grid grid-cols-1 items-center gap-2 sm:my-4 sm:grid-cols-[auto_1fr_auto] sm:gap-4">
              <div className="hidden sm:block">
                <SeatBadge
                  name={PLAYER_NAMES[1]}
                  orientation="vertical"
                  isDealer={round.dealer === 1}
                  isActive={resolvingTrick === null && round.currentPlayer === 1}
                  bid={round.bids[1]}
                  tricksWon={round.tricksWon[1]}
                  cardsLeft={round.hands[1].length}
                  isRoundOver={round.phase === "round_over"}
                  recentAction={seatCallout?.seat === 1 ? seatCallout.text : null}
                />
              </div>

              {/* Center Trick Arena */}
              <div className="relative flex min-h-[155px] flex-col items-center justify-center sm:min-h-[220px]">
                {/* Status Banner */}
                <div
                  className={cn(
                    "mb-2 max-w-full truncate rounded-full border px-3 py-0.5 text-[11px] font-semibold shadow-sm backdrop-blur-md transition-all sm:mb-3 sm:px-3.5 sm:py-1 sm:text-xs",
                    resolvingTrick
                      ? "border-amber-400/60 bg-amber-400/20 text-amber-200"
                      : isHumanTurn
                        ? "border-amber-400/45 bg-[#091e17]/90 text-amber-200"
                        : "border-emerald-400/20 bg-[#081a14]/80 text-emerald-200/85"
                  )}
                >
                  {statusText}
                </div>

                {/* 4-Card Trick Diamond */}
                <div className="grid h-36 w-48 grid-cols-3 grid-rows-3 place-items-center sm:h-44 sm:w-56">
                  {/* North play (Seat 2) */}
                  <div className="col-start-2 row-start-1">
                    {trickBySeat.has(2) && (
                      <div key={trickBySeat.get(2)} className="animate-card-north">
                        <PlayingCard
                          card={trickBySeat.get(2)!}
                          trumpSuit={round.trumpSuit}
                          size="md"
                          winner={resolvingTrick?.winner === 2}
                        />
                      </div>
                    )}
                  </div>

                  {/* West play (Seat 1) */}
                  <div className="col-start-1 row-start-2">
                    {trickBySeat.has(1) && (
                      <div key={trickBySeat.get(1)} className="animate-card-west">
                        <PlayingCard
                          card={trickBySeat.get(1)!}
                          trumpSuit={round.trumpSuit}
                          size="md"
                          winner={resolvingTrick?.winner === 1}
                        />
                      </div>
                    )}
                  </div>

                  {/* East play (Seat 3) */}
                  <div className="col-start-3 row-start-2">
                    {trickBySeat.has(3) && (
                      <div key={trickBySeat.get(3)} className="animate-card-east">
                        <PlayingCard
                          card={trickBySeat.get(3)!}
                          trumpSuit={round.trumpSuit}
                          size="md"
                          winner={resolvingTrick?.winner === 3}
                        />
                      </div>
                    )}
                  </div>

                  {/* South play (You, Seat 0) */}
                  <div className="col-start-2 row-start-3">
                    {trickBySeat.has(0) && (
                      <div key={trickBySeat.get(0)} className="animate-card-south">
                        <PlayingCard
                          card={trickBySeat.get(0)!}
                          trumpSuit={round.trumpSuit}
                          size="md"
                          winner={resolvingTrick?.winner === 0}
                        />
                      </div>
                    )}
                  </div>
                </div>
              </div>

              <div className="hidden sm:block">
                <SeatBadge
                  name={PLAYER_NAMES[3]}
                  orientation="vertical"
                  isDealer={round.dealer === 3}
                  isActive={resolvingTrick === null && round.currentPlayer === 3}
                  bid={round.bids[3]}
                  tricksWon={round.tricksWon[3]}
                  cardsLeft={round.hands[3].length}
                  isRoundOver={round.phase === "round_over"}
                  recentAction={seatCallout?.seat === 3 ? seatCallout.text : null}
                />
              </div>
            </div>

            {/* Bottom Seat Badge (You) */}
            <div className="flex flex-col items-center gap-2">
              <SeatBadge
                name={PLAYER_NAMES[0]}
                isHuman
                isDealer={round.dealer === 0}
                isActive={isHumanTurn}
                bid={round.bids[0]}
                tricksWon={round.tricksWon[0]}
                cardsLeft={round.hands[0].length}
                isRoundOver={round.phase === "round_over"}
              />
            </div>

            {/* Round Over / Match Complete Overlay */}
            {round.phase === "round_over" && resolvingTrick === null && round.roundScores && (
              <div className="absolute inset-0 z-20 flex items-center justify-center bg-[#04100c]/75 p-4 backdrop-blur-sm">
                <Card className="w-full max-w-md border-amber-400/35">
                  <CardHeader className="text-center">
                    <div className="mx-auto mb-1 flex h-10 w-10 items-center justify-center rounded-full bg-amber-400/20 text-amber-300">
                      <Trophy className="h-5 w-5" />
                    </div>
                    <CardTitle className="text-lg">
                      {match.matchOver
                        ? `Match Complete — ${matchWinners.join(" & ")} ${matchWinners.length > 1 ? "Tie!" : "Wins!"}`
                        : `Round ${match.roundIndex + 1} Complete (${round.handSize} ${round.handSize === 1 ? "Card" : "Cards"})`}
                    </CardTitle>
                  </CardHeader>

                  <CardContent className="space-y-4">
                    <div className="space-y-2">
                      {PLAYER_NAMES.map((name, seat) => {
                        const bid = round.bids[seat] ?? 0;
                        const won = round.tricksWon[seat];
                        const pts = round.roundScores![seat];
                        const made = pts > 0;
                        return (
                          <div
                            key={name}
                            className="flex items-center justify-between rounded-xl border border-emerald-400/15 bg-emerald-950/60 px-3 py-2 text-sm"
                          >
                            <div>
                              <span className="font-bold text-emerald-50">{name}</span>
                              <span className="ml-2 text-xs text-emerald-300/70">
                                Bid {bid}, Won {won}
                              </span>
                            </div>
                            <div className="flex items-center gap-3 tabular-nums">
                              <Badge variant={made ? "success" : "destructive"}>
                                {made ? `+${pts}` : "0"}
                              </Badge>
                              <span className="w-12 text-right font-bold text-emerald-100">
                                {displayTotals[seat]}
                              </span>
                            </div>
                          </div>
                        );
                      })}
                    </div>

                    {match.matchOver ? (
                      <Button className="w-full" size="lg" onClick={handleNewMatch}>
                        <RotateCcw className="h-4 w-4" />
                        Play New 10 → 1 Match
                      </Button>
                    ) : (
                      <Button className="w-full" size="lg" onClick={handleAdvanceRound}>
                        {match.roundIndex + 1 < DEFAULT_LADDER.length
                          ? `Deal Next Round (${DEFAULT_LADDER[match.roundIndex + 1]} ${DEFAULT_LADDER[match.roundIndex + 1] === 1 ? "Card" : "Cards"}) →`
                          : "Finish Match →"}
                      </Button>
                    )}
                  </CardContent>
                </Card>
              </div>
            )}
          </div>

          {/* Human Action Dock: Bidding Bar + Your Hand */}
          <Card className="border-emerald-400/20">
            <CardContent className="space-y-3 p-3 sm:space-y-4 sm:p-4">
              {/* Bidding Controls */}
              {isHumanTurn && round.phase === "bidding" && (
                <div className="space-y-2">
                  <div className="flex items-center justify-between gap-2">
                    <span className="whitespace-nowrap text-[11px] font-bold uppercase tracking-wider text-amber-300 sm:text-xs">
                      Place Your Bid (0–{round.handSize})
                    </span>
                    <span className="hidden text-xs text-emerald-300/70 sm:inline">
                      Exact bid = 10 + bid pts · Miss = 0
                    </span>
                  </div>
                  <div className="grid grid-cols-6 gap-1.5 sm:flex sm:flex-wrap sm:gap-2">
                    {legalBids.map((bid) => {
                      const actionIdx = BID_ACTION_OFFSET + bid;
                      const prob =
                        coachEnabled && coachPrediction
                          ? coachPrediction.probs[actionIdx]
                          : null;
                      const isBest =
                        coachEnabled &&
                        coachPrediction !== null &&
                        coachPrediction.bestAction === actionIdx;

                      return (
                        <button
                          key={bid}
                          type="button"
                          onClick={() => handleHumanBid(bid)}
                          className={cn(
                            "flex flex-col items-center justify-center rounded-xl border px-2 py-1.5 transition-all cursor-pointer active:scale-95 sm:min-w-[54px] sm:px-3 sm:py-2",
                            isBest
                              ? "border-amber-400 bg-amber-400/20 text-amber-100 ring-2 ring-amber-400/50 hover:bg-amber-400/30"
                              : "border-emerald-400/25 bg-emerald-950/75 text-emerald-50 hover:border-amber-300/60 hover:bg-emerald-900/80"
                          )}
                        >
                          <span className="text-sm font-extrabold tabular-nums sm:text-base">
                            {bid}
                          </span>
                          {prob !== null && (
                            <span
                              className={cn(
                                "text-[10px] font-bold tabular-nums",
                                isBest ? "text-amber-300" : "text-emerald-300/75"
                              )}
                            >
                              {Math.round(prob * 100)}%
                            </span>
                          )}
                        </button>
                      );
                    })}
                  </div>
                </div>
              )}

              {/* Rule Hint Bar */}
              {playRuleHint && (
                <div className="flex items-center gap-2 rounded-lg border border-amber-400/25 bg-amber-400/10 px-3 py-1.5 text-xs font-medium text-amber-200">
                  <span>{playRuleHint}</span>
                </div>
              )}

              {/* Your Fanned Hand: 2 neat rows of 5 on mobile (no scrolling!), 1 crisp row on desktop */}
              <div
                className={cn(
                  "flex flex-wrap items-end justify-center gap-x-1.5 gap-y-2 pt-3 pb-1 sm:flex-nowrap sm:pt-5 sm:pb-2",
                  sortedHumanHand.length >= 9 ? "sm:gap-1.5" : "sm:gap-2.5"
                )}
              >
                {sortedHumanHand.length === 0 ? (
                  <p className="py-6 text-xs text-emerald-300/55">No cards remaining this round</p>
                ) : (
                  sortedHumanHand.map((card) => {
                    const playable =
                      isHumanTurn && round.phase === "playing" && legalCardsSet.has(card);
                    const dimmed =
                      isHumanTurn && round.phase === "playing" && !legalCardsSet.has(card);
                    const prob =
                      coachEnabled &&
                      coachPrediction &&
                      round.phase === "playing" &&
                      playable
                        ? coachPrediction.probs[card]
                        : null;
                    const isBest =
                      coachEnabled &&
                      coachPrediction !== null &&
                      round.phase === "playing" &&
                      coachPrediction.bestAction === card;

                    return (
                      <PlayingCard
                        key={card}
                        card={card}
                        trumpSuit={round.trumpSuit}
                        size="lg"
                        playable={playable}
                        dimmed={dimmed}
                        coachProb={prob}
                        coachBest={isBest}
                        onClick={playable ? () => handleHumanPlayCard(card) : undefined}
                      />
                    );
                  })
                )}
              </div>
            </CardContent>
          </Card>
        </section>

        {/* Right Sidebar: Coach Mode + Activity Log + Ladder Scoreboard */}
        <aside className="flex flex-col gap-3">
          <CoachPanel
            enabled={coachEnabled}
            phase={round.phase}
            isHumanTurn={isHumanTurn}
            prediction={coachPrediction}
          />
          <TableLogPanel entries={tableLog} />
          <ScoreboardPanel
            playerNames={PLAYER_NAMES}
            totalScores={displayTotals}
            history={match.history}
            currentRoundIndex={match.roundIndex}
            ladder={DEFAULT_LADDER}
          />
        </aside>
      </main>

      {/* Quick Rules Modal */}
      {showRules && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm"
          onClick={() => setShowRules(false)}
        >
          <Card
            className="w-full max-w-lg border-emerald-400/25"
            onClick={(e) => e.stopPropagation()}
          >
            <CardHeader className="flex flex-row items-center justify-between">
              <CardTitle className="text-base">Oh Hell — Official v1 Rules</CardTitle>
              <Button variant="ghost" size="icon" onClick={() => setShowRules(false)}>
                <X className="h-4 w-4" />
              </Button>
            </CardHeader>
            <CardContent className="space-y-2.5 text-xs leading-relaxed text-emerald-100/85">
              <p>
                <strong className="text-amber-300">Ladder:</strong> 10 rounds descending from{" "}
                <strong>10 cards down to 1 card</strong>. Dealer rotates clockwise every round.
              </p>
              <p>
                <strong className="text-amber-300">Trump:</strong> After dealing, the next deck
                card is flipped face-up. Its suit is trump, and that exact card is out of play.
              </p>
              <p>
                <strong className="text-amber-300">Bidding:</strong> Starting left of the
                dealer, predict the exact number of tricks you will win (0 to hand size; no
                dealer hook in v1).
              </p>
              <p>
                <strong className="text-amber-300">Breaking Trump:</strong> You must follow the
                led suit if able. You cannot lead trump until someone plays trump (trumping in
                when void), unless your entire remaining hand is trump.
              </p>
              <p>
                <strong className="text-amber-300">Scoring:</strong> Hit your bid exactly for{" "}
                <strong>10 + bid</strong> points. Miss over or under for <strong>0</strong>{" "}
                points. Highest total after the 1-card round wins!
              </p>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  );
}
