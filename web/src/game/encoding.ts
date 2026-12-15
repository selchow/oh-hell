/**
 * Exact TypeScript mirror of ml/oh_hell/encoding.py (V2, V3-A and V3-B).
 *
 * Suit Canonicalization: Trump is ALWAYS rotated to canonical suit 0
 * (`canonSuit = (suit - trumpSuit + 4) % 4`) for both observations and card actions.
 * Verified bit-for-bit against parity_fixtures.json in parity.test.ts.
 */

import { NUM_CARDS, NUM_RANKS, NUM_SUITS, rankOf, suitOf, type SuitValue } from "./cards";
import { getLegalBids, getLegalCards, MAX_HAND_SIZE, NUM_PLAYERS, type RoundState } from "./engine";

export const NUM_CARD_ACTIONS = NUM_CARDS; // 52 (0..51 canonical cards)
export const NUM_BID_ACTIONS = MAX_HAND_SIZE + 1; // 11 (52..62 bids 0..10)
export const BID_ACTION_OFFSET = NUM_CARD_ACTIONS; // 52
export const ACTION_SPACE_SIZE = NUM_CARD_ACTIONS + NUM_BID_ACTIONS; // 63
export const OBS_SIZE = 463;
export const VOID_OBS_SIZE = OBS_SIZE + (NUM_PLAYERS - 1) * NUM_SUITS;

export const COUNT_OBS_SIZE = VOID_OBS_SIZE + 2 * NUM_CARDS;

const IDX_PHASE = 0;
const IDX_TRUMP_BROKEN = 1;
const OFFSET_MY_HAND = 2;
const OFFSET_TRUMP_CARD = 54;
const OFFSET_PLAYED_CARDS = 106;
const OFFSET_TRICK_LEFT = 158;
const OFFSET_TRICK_ACROSS = 210;
const OFFSET_TRICK_RIGHT = 262;
const OFFSET_BEATS_TRICK = 314;
const OFFSET_BOSS_CARDS = 366;
const OFFSET_LEAD_SUIT = 418;
const OFFSET_BIDS = 422;
const OFFSET_HAS_BID = 426;
const OFFSET_TRICKS_WON = 430;
const OFFSET_TRICKS_NEEDED = 434;
const OFFSET_AT_OR_OVER_BID = 438;
const OFFSET_BUSTED = 442;
const OFFSET_DEALER = 446;

const IDX_HAND_SIZE = 450;
const IDX_TRICKS_REMAINING = 451;
const IDX_TABLE_OVER_UNDER = 452;
const IDX_TRICK_PROGRESS = 453;
const IDX_ACTING_LAST = 454;
const IDX_WINNING_IS_TRUMP = 455;
const IDX_WINNING_RANK = 456;
const IDX_MY_TRUMP_COUNT = 457;
const IDX_MY_HIGH_TRUMPS = 458;
const IDX_MY_OFFSUIT_ACES = 459;
const IDX_MY_OFFSUIT_KINGS = 460;
const IDX_MY_VOID_SUITS = 461;
const IDX_CAN_BEAT_TRICK = 462;

const TRICK_OFFSETS_BY_REL: readonly (number | null)[] = [
  null,
  OFFSET_TRICK_LEFT,
  OFFSET_TRICK_ACROSS,
  OFFSET_TRICK_RIGHT,
];

export function canonSuit(suit: number, trumpSuit: SuitValue): number {
  return (suit - trumpSuit + NUM_SUITS) % NUM_SUITS;
}

export function realSuit(cSuit: number, trumpSuit: SuitValue): SuitValue {
  return ((cSuit + trumpSuit) % NUM_SUITS) as SuitValue;
}

export function cardToCanon(card: number, trumpSuit: SuitValue): number {
  return canonSuit(suitOf(card), trumpSuit) * NUM_RANKS + rankOf(card);
}

export function canonToCard(canonCard: number, trumpSuit: SuitValue): number {
  const cSuit = Math.floor(canonCard / NUM_RANKS);
  const rank = canonCard % NUM_RANKS;
  return realSuit(cSuit, trumpSuit) * NUM_RANKS + rank;
}

function currentTrickWinnerCard(state: RoundState): number | null {
  if (state.currentTrick.length === 0 || state.leadSuit === null) return null;

  let bestCard = state.currentTrick[0][1];
  let bestIsTrump = suitOf(bestCard) === state.trumpSuit;
  let bestRank = rankOf(bestCard);

  for (let i = 1; i < state.currentTrick.length; i++) {
    const card = state.currentTrick[i][1];
    const s = suitOf(card);
    const r = rankOf(card);
    const isTrump = s === state.trumpSuit;
    if (isTrump) {
      if (!bestIsTrump || r > bestRank) {
        bestCard = card;
        bestIsTrump = true;
        bestRank = r;
      }
    } else if (!bestIsTrump && s === state.leadSuit && r > bestRank) {
      bestCard = card;
      bestRank = r;
    }
  }
  return bestCard;
}

function cardBeats(
  card: number,
  bestCard: number,
  leadSuit: SuitValue,
  trumpSuit: SuitValue
): boolean {
  const s = suitOf(card);
  const r = rankOf(card);
  const bestIsTrump = suitOf(bestCard) === trumpSuit;
  const bestRank = rankOf(bestCard);

  if (s === trumpSuit) {
    return !bestIsTrump || r > bestRank;
  }
  if (!bestIsTrump && s === leadSuit) {
    return r > bestRank;
  }
  return false;
}

export function encodeObservation(state: RoundState, seat?: number, includeVoids = false, includeCounts = false): Float32Array {
  const actor = seat ?? state.currentPlayer ?? 0;
  const trumpSuit = state.trumpSuit;
  const obs = new Float32Array(includeCounts ? COUNT_OBS_SIZE : includeVoids ? VOID_OBS_SIZE : OBS_SIZE);

  // 1. Phase & trump-broken flags
  const isPlaying = state.phase === "playing";
  obs[IDX_PHASE] = isPlaying ? 1.0 : 0.0;
  obs[IDX_TRUMP_BROKEN] = state.trumpBroken ? 1.0 : 0.0;

  // 2. My hand (canonical multi-hot) + hand summary counters
  const myHand = state.hands[actor];
  let trumpCount = 0;
  let highTrumpCount = 0;
  let offsuitAces = 0;
  let offsuitKings = 0;
  const suitCounts = [0, 0, 0, 0];

  for (const card of myHand) {
    obs[OFFSET_MY_HAND + cardToCanon(card, trumpSuit)] = 1.0;
    const s = suitOf(card);
    const r = rankOf(card);
    suitCounts[s] += 1;
    if (s === trumpSuit) {
      trumpCount += 1;
      if (r >= 9) highTrumpCount += 1;
    } else {
      if (r === 12) offsuitAces += 1;
      else if (r === 11) offsuitKings += 1;
    }
  }

  let voidNonTrump = 0;
  for (let s = 0; s < NUM_SUITS; s++) {
    if (s !== trumpSuit && suitCounts[s] === 0) voidNonTrump += 1;
  }

  // 3. Flipped trump card (canonical suit 0)
  obs[OFFSET_TRUMP_CARD + cardToCanon(state.trumpCard, trumpSuit)] = 1.0;

  // 4. Prior completed-trick played cards (canonical)
  for (const card of state.playedCards) {
    obs[OFFSET_PLAYED_CARDS + cardToCanon(card, trumpSuit)] = 1.0;
  }

  // 5. Active trick cards by relative seat 1..3 (canonical)
  for (const [player, card] of state.currentTrick) {
    const rel = (player - actor + NUM_PLAYERS) % NUM_PLAYERS;
    const offset = TRICK_OFFSETS_BY_REL[rel];
    if (offset !== null) {
      obs[offset + cardToCanon(card, trumpSuit)] = 1.0;
    }
  }

  // 6. Public card-counting: cards in my hand with no higher unplayed card remaining
  const knownCards = new Set<number>(state.playedCards);
  knownCards.add(state.trumpCard);
  for (const [, c] of state.currentTrick) knownCards.add(c);
  for (const c of myHand) knownCards.add(c);

  for (const card of myHand) {
    const s = suitOf(card);
    const r = rankOf(card);
    const index = cardToCanon(card, trumpSuit);
    let higher = 0;
    for (let rank = r + 1; rank < NUM_RANKS; rank++) {
      if (!knownCards.has(s * NUM_RANKS + rank)) higher++;
    }
    if (higher === 0) obs[OFFSET_BOSS_CARDS + index] = 1;
    if (includeCounts) {
      let lower = 0;
      for (let rank = 0; rank < r; rank++) {
        if (!knownCards.has(s * NUM_RANKS + rank)) lower++;
      }
      obs[VOID_OBS_SIZE + index] = higher / (NUM_RANKS - 1);
      obs[VOID_OBS_SIZE + NUM_CARDS + index] = lower / (NUM_RANKS - 1);
    }
  }

  // 7. Current trick winner + which legal cards beat the table right now
  const bestCard = currentTrickWinnerCard(state);
  let canBeat = false;
  if (isPlaying) {
    if (bestCard === null) {
      canBeat = true;
    } else if (state.leadSuit !== null) {
      obs[IDX_WINNING_IS_TRUMP] = suitOf(bestCard) === trumpSuit ? 1.0 : 0.0;
      obs[IDX_WINNING_RANK] = (rankOf(bestCard) + 1) / NUM_RANKS;
      for (const card of getLegalCards(state, actor)) {
        if (cardBeats(card, bestCard, state.leadSuit, trumpSuit)) {
          obs[OFFSET_BEATS_TRICK + cardToCanon(card, trumpSuit)] = 1.0;
          canBeat = true;
        }
      }
    }
  }

  // 8. Lead suit (canonical)
  if (state.leadSuit !== null) {
    obs[OFFSET_LEAD_SUIT + canonSuit(state.leadSuit, trumpSuit)] = 1.0;
  }

  // 9. Seat-relative bids, tricks won, tricks needed, at/over bid, busted, dealer
  const invMax = 1.0 / MAX_HAND_SIZE;
  let sumPlacedBids = 0;
  for (let rel = 0; rel < NUM_PLAYERS; rel++) {
    const absSeat = (actor + rel) % NUM_PLAYERS;
    const bid = state.bids[absSeat];
    const won = state.tricksWon[absSeat];
    obs[OFFSET_TRICKS_WON + rel] = won * invMax;
    if (bid !== null) {
      sumPlacedBids += bid;
      obs[OFFSET_BIDS + rel] = bid * invMax;
      obs[OFFSET_HAS_BID + rel] = 1.0;
      obs[OFFSET_TRICKS_NEEDED + rel] = (bid - won) * invMax;
      if (won >= bid) obs[OFFSET_AT_OR_OVER_BID + rel] = 1.0;
      if (won > bid) obs[OFFSET_BUSTED + rel] = 1.0;
    }
  }

  const dealerRel = (state.dealer - actor + NUM_PLAYERS) % NUM_PLAYERS;
  obs[OFFSET_DEALER + dealerRel] = 1.0;

  // 10. Global round & hand summary scalars
  const completedTricksCount = Math.floor(state.playedCards.length / NUM_PLAYERS);
  obs[IDX_HAND_SIZE] = state.handSize * invMax;
  obs[IDX_TRICKS_REMAINING] = (state.handSize - completedTricksCount) * invMax;
  const overUnder = (sumPlacedBids - state.handSize) * invMax;
  obs[IDX_TABLE_OVER_UNDER] = Math.max(-1.0, Math.min(1.0, overUnder));
  obs[IDX_TRICK_PROGRESS] = state.currentTrick.length / 3.0;
  obs[IDX_ACTING_LAST] = isPlaying && state.currentTrick.length === 3 ? 1.0 : 0.0;

  obs[IDX_MY_TRUMP_COUNT] = trumpCount * invMax;
  obs[IDX_MY_HIGH_TRUMPS] = highTrumpCount / 4.0;
  obs[IDX_MY_OFFSUIT_ACES] = offsuitAces / 3.0;
  obs[IDX_MY_OFFSUIT_KINGS] = offsuitKings / 3.0;
  obs[IDX_MY_VOID_SUITS] = voidNonTrump / 3.0;
  obs[IDX_CAN_BEAT_TRICK] = canBeat ? 1.0 : 0.0;

  if (includeVoids || includeCounts) {
    // A failure to follow proves a void for the rest of this round.
    const observe = (plays: RoundState["currentTrick"], lead: SuitValue) => {
      for (const [player, card] of plays) {
        if (player === actor || suitOf(card) === lead) continue;
        const row = (player - actor + NUM_PLAYERS) % NUM_PLAYERS - 1;
        obs[OBS_SIZE + row * NUM_SUITS + canonSuit(lead, trumpSuit)] = 1;
      }
    };
    for (const trick of state.completedTricks) observe(trick.plays, trick.leadSuit);
    if (state.leadSuit !== null) observe(state.currentTrick, state.leadSuit);
  }
  return obs;
}

export function encodeActionMask(state: RoundState, seat?: number): boolean[] {
  const mask = new Array<boolean>(ACTION_SPACE_SIZE).fill(false);
  if (state.phase === "bidding") {
    for (const bid of getLegalBids(state, seat)) {
      mask[BID_ACTION_OFFSET + bid] = true;
    }
  } else if (state.phase === "playing") {
    for (const card of getLegalCards(state, seat)) {
      mask[cardToCanon(card, state.trumpSuit)] = true;
    }
  }
  return mask;
}

export function maskedSoftmax(logits: ArrayLike<number>, mask: readonly boolean[]): Float32Array {
  let maxLogit = -Infinity;
  for (let i = 0; i < ACTION_SPACE_SIZE; i++) {
    if (mask[i] && logits[i] > maxLogit) {
      maxLogit = logits[i];
    }
  }

  const probs = new Float32Array(ACTION_SPACE_SIZE);
  let sumExp = 0;
  for (let i = 0; i < ACTION_SPACE_SIZE; i++) {
    if (mask[i]) {
      const e = Math.exp(logits[i] - maxLogit);
      probs[i] = e;
      sumExp += e;
    }
  }

  if (sumExp > 0) {
    for (let i = 0; i < ACTION_SPACE_SIZE; i++) {
      probs[i] /= sumExp;
    }
  }
  return probs;
}
