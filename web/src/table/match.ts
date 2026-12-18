import { dealRound, type RoundState } from "@/game/engine";
import { names } from "./table";

export type Score = { size: number; points: readonly number[] };
export type Match = { round: RoundState; history: Score[]; auto: boolean };
export type Library = {
  active: Match | null;
  recent: { date: number; scores: Score[] }[];
};

export function start(size: number, auto: boolean): Match {
  return { round: dealRound(size, 0), history: [], auto };
}

export function totalsFor(scores: Score[]) {
  return names.map((_, i) => scores.reduce((sum, s) => sum + s.points[i], 0));
}

export function saveMatch(library: Library, match: Match): Library {
  const { round, history } = match;
  if (round.handSize !== 1 || !round.roundScores) return { ...library, active: match };
  const scores = [...history, { size: 1, points: round.roundScores }];
  return {
    active: null,
    recent: [{ date: Date.now(), scores }, ...library.recent].slice(0, 20),
  };
}

export const storageKey = "oh-hell.matches.v1";

export function loadLibrary(): Library {
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) ?? "null");
    if (Array.isArray(saved?.recent) && (!saved.active || saved.active.round?.hands?.length === 4))
      return saved;
  } catch {
    // Private browsing and storage policies can prevent access.
  }
  return { active: null, recent: [] };
}
