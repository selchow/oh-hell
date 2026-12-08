/**
 * Pure, immutable TypeScript Oh Hell v1 game engine mirroring ml/oh_hell/engine.py.
 */

import { createShuffledDeck, rankOf, suitOf, type SuitValue } from "./cards";

export const NUM_PLAYERS = 4;
export const MAX_HAND_SIZE = 10;
export const DEFAULT_LADDER: readonly number[] = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1];

export type Phase = "bidding" | "playing" | "round_over";

export interface CompletedTrick {
  readonly leader: number;
  readonly plays: readonly (readonly [number, number])[]; // [seat, cardId]
  readonly leadSuit: SuitValue;
  readonly winner: number;
}

export interface RoundState {
  readonly handSize: number;
  readonly dealer: number;
  readonly trumpCard: number;
  readonly trumpSuit: SuitValue;
  readonly phase: Phase;
  readonly currentPlayer: number | null;
  readonly hands: readonly (readonly number[])[];
  readonly bids: readonly (number | null)[];
  readonly tricksWon: readonly number[];
  readonly trumpBroken: boolean;
  readonly trickLeader: number;
  readonly currentTrick: readonly (readonly [number, number])[];
  readonly leadSuit: SuitValue | null;
  readonly playedCards: readonly number[];
  readonly completedTricks: readonly CompletedTrick[];
  readonly roundScores: readonly number[] | null;
}

export function scoreBid(bid: number, tricksWon: number): number {
  return tricksWon === bid ? 10 + bid : 0;
}

export function dealRound(handSize: number, dealer: number): RoundState {
  const deck = createShuffledDeck();
  const hands: number[][] = [];
  let offset = 0;
  for (let seat = 0; seat < NUM_PLAYERS; seat++) {
    hands.push(deck.slice(offset, offset + handSize).sort((a, b) => a - b));
    offset += handSize;
  }

  const trumpCard = deck[offset];
  const trumpSuit = suitOf(trumpCard);
  const firstActor = (dealer + 1) % NUM_PLAYERS;

  return {
    handSize,
    dealer,
    trumpCard,
    trumpSuit,
    phase: "bidding",
    currentPlayer: firstActor,
    hands,
    bids: [null, null, null, null],
    tricksWon: [0, 0, 0, 0],
    trumpBroken: false,
    trickLeader: firstActor,
    currentTrick: [],
    leadSuit: null,
    playedCards: [],
    completedTricks: [],
    roundScores: null,
  };
}

export function getLegalBids(state: RoundState, seat?: number): number[] {
  if (state.phase !== "bidding") return [];
  const actor = seat ?? state.currentPlayer;
  if (actor === null || actor !== state.currentPlayer) return [];
  return Array.from({ length: state.handSize + 1 }, (_, b) => b);
}

export function getLegalCards(state: RoundState, seat?: number): number[] {
  if (state.phase !== "playing") return [];
  const actor = seat ?? state.currentPlayer;
  if (actor === null || actor !== state.currentPlayer) return [];

  const hand = state.hands[actor];

  // Following suit
  if (state.leadSuit !== null) {
    const matching = hand.filter((c) => suitOf(c) === state.leadSuit);
    return matching.length > 0 ? matching : [...hand];
  }

  // Leading: must break trump unless entire remaining hand is trump
  if (!state.trumpBroken) {
    const nonTrump = hand.filter((c) => suitOf(c) !== state.trumpSuit);
    return nonTrump.length > 0 ? nonTrump : [...hand];
  }

  return [...hand];
}

export function placeBid(state: RoundState, bid: number): RoundState {
  if (state.phase !== "bidding" || state.currentPlayer === null) {
    throw new Error(`Cannot place bid during phase "${state.phase}"`);
  }
  const allowed = getLegalBids(state);
  if (!allowed.includes(bid)) {
    throw new Error(`Illegal bid ${bid} for player ${state.currentPlayer}`);
  }

  const nextBids = [...state.bids];
  nextBids[state.currentPlayer] = bid;

  const allBid = nextBids.every((b) => b !== null);
  if (allBid) {
    const firstLeader = (state.dealer + 1) % NUM_PLAYERS;
    return {
      ...state,
      bids: nextBids,
      phase: "playing",
      trickLeader: firstLeader,
      currentPlayer: firstLeader,
    };
  }

  return {
    ...state,
    bids: nextBids,
    currentPlayer: (state.currentPlayer + 1) % NUM_PLAYERS,
  };
}

function determineTrickWinner(
  trick: readonly (readonly [number, number])[],
  leadSuit: SuitValue,
  trumpSuit: SuitValue
): number {
  const trumpPlays = trick.filter(([, card]) => suitOf(card) === trumpSuit);
  const contenders =
    trumpPlays.length > 0
      ? trumpPlays
      : trick.filter(([, card]) => suitOf(card) === leadSuit);

  let best = contenders[0];
  for (let i = 1; i < contenders.length; i++) {
    if (rankOf(contenders[i][1]) > rankOf(best[1])) {
      best = contenders[i];
    }
  }
  return best[0];
}

export interface PlayCardResult {
  readonly nextState: RoundState;
  readonly completedTrick: CompletedTrick | null;
}

export function playCard(state: RoundState, card: number): PlayCardResult {
  if (state.phase !== "playing" || state.currentPlayer === null) {
    throw new Error(`Cannot play card during phase "${state.phase}"`);
  }
  const allowed = getLegalCards(state);
  if (!allowed.includes(card)) {
    throw new Error(`Illegal card ${card} for player ${state.currentPlayer}`);
  }

  const seat = state.currentPlayer;
  const nextHands = state.hands.map((hand, idx) =>
    idx === seat ? hand.filter((c) => c !== card) : hand
  );

  const cardSuit = suitOf(card);
  const nextLeadSuit = state.leadSuit ?? cardSuit;
  const nextTrumpBroken = state.trumpBroken || cardSuit === state.trumpSuit;
  const nextTrick: [number, number][] = [...state.currentTrick.map((p) => [p[0], p[1]] as [number, number]), [seat, card]];

  if (nextTrick.length < NUM_PLAYERS) {
    return {
      nextState: {
        ...state,
        hands: nextHands,
        leadSuit: nextLeadSuit,
        trumpBroken: nextTrumpBroken,
        currentTrick: nextTrick,
        currentPlayer: (seat + 1) % NUM_PLAYERS,
      },
      completedTrick: null,
    };
  }

  // Trick complete
  const winner = determineTrickWinner(nextTrick, nextLeadSuit, state.trumpSuit);
  const nextTricksWon = [...state.tricksWon];
  nextTricksWon[winner] += 1;

  const trickRecord: CompletedTrick = {
    leader: state.trickLeader,
    plays: nextTrick,
    leadSuit: nextLeadSuit,
    winner,
  };

  const nextCompletedTricks = [...state.completedTricks, trickRecord];
  const nextPlayedCards = [...state.playedCards, ...nextTrick.map(([, c]) => c)];

  if (nextCompletedTricks.length === state.handSize) {
    const roundScores = state.bids.map((b, idx) =>
      scoreBid(b ?? 0, nextTricksWon[idx])
    );
    return {
      nextState: {
        ...state,
        hands: nextHands,
        trumpBroken: nextTrumpBroken,
        tricksWon: nextTricksWon,
        currentTrick: [],
        leadSuit: null,
        playedCards: nextPlayedCards,
        completedTricks: nextCompletedTricks,
        phase: "round_over",
        currentPlayer: null,
        roundScores,
      },
      completedTrick: trickRecord,
    };
  }

  return {
    nextState: {
      ...state,
      hands: nextHands,
      trumpBroken: nextTrumpBroken,
      tricksWon: nextTricksWon,
      currentTrick: [],
      leadSuit: null,
      playedCards: nextPlayedCards,
      completedTricks: nextCompletedTricks,
      trickLeader: winner,
      currentPlayer: winner,
    },
    completedTrick: trickRecord,
  };
}
