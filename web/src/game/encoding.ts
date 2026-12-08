/**
 * Exact TypeScript mirror of ml/oh_hell/encoding.py.
 * Verified bit-for-bit against parity_fixtures.json in parity.test.ts.
 */

import { NUM_CARDS } from "./cards";
import { getLegalBids, getLegalCards, MAX_HAND_SIZE, NUM_PLAYERS, type RoundState } from "./engine";

export const NUM_CARD_ACTIONS = NUM_CARDS; // 52 (0..51)
export const NUM_BID_ACTIONS = MAX_HAND_SIZE + 1; // 11 (52..62)
export const BID_ACTION_OFFSET = NUM_CARD_ACTIONS; // 52
export const ACTION_SPACE_SIZE = NUM_CARD_ACTIONS + NUM_BID_ACTIONS; // 63
export const OBS_SIZE = 339;

const IDX_PHASE = 0;
const IDX_TRUMP_BROKEN = 1;
const OFFSET_MY_HAND = 2;
const OFFSET_TRUMP_SUIT = 54;
const OFFSET_TRUMP_CARD = 58;
const OFFSET_PLAYED_CARDS = 110;
const OFFSET_TRICK_LEFT = 162;
const OFFSET_TRICK_ACROSS = 214;
const OFFSET_TRICK_RIGHT = 266;
const OFFSET_LEAD_SUIT = 318;
const OFFSET_BIDS = 322;
const OFFSET_HAS_BID = 326;
const OFFSET_TRICKS_WON = 330;
const OFFSET_DEALER = 334;
const IDX_HAND_SIZE = 338;

const TRICK_OFFSETS_BY_REL: readonly (number | null)[] = [
  null,
  OFFSET_TRICK_LEFT,
  OFFSET_TRICK_ACROSS,
  OFFSET_TRICK_RIGHT,
];

export function encodeObservation(state: RoundState, seat?: number): Float32Array {
  const actor = seat ?? state.currentPlayer ?? 0;
  const obs = new Float32Array(OBS_SIZE);

  // 1. Phase & trump-broken flags
  obs[IDX_PHASE] = state.phase === "playing" ? 1.0 : 0.0;
  obs[IDX_TRUMP_BROKEN] = state.trumpBroken ? 1.0 : 0.0;

  // 2. My hand (multi-hot)
  for (const card of state.hands[actor]) {
    obs[OFFSET_MY_HAND + card] = 1.0;
  }

  // 3. Trump suit & exact flipped trump card
  obs[OFFSET_TRUMP_SUIT + state.trumpSuit] = 1.0;
  obs[OFFSET_TRUMP_CARD + state.trumpCard] = 1.0;

  // 4. Cards played in completed prior tricks
  for (const card of state.playedCards) {
    obs[OFFSET_PLAYED_CARDS + card] = 1.0;
  }

  // 5. Cards currently on the table in the active trick (by relative seat 1..3)
  for (const [player, card] of state.currentTrick) {
    const rel = (player - actor + NUM_PLAYERS) % NUM_PLAYERS;
    const offset = TRICK_OFFSETS_BY_REL[rel];
    if (offset !== null) {
      obs[offset + card] = 1.0;
    }
  }

  // 6. Lead suit of current trick
  if (state.leadSuit !== null) {
    obs[OFFSET_LEAD_SUIT + state.leadSuit] = 1.0;
  }

  // 7. Seat-relative bids, has-bid flags, tricks won, and dealer seat
  const invMax = 1.0 / MAX_HAND_SIZE;
  for (let rel = 0; rel < NUM_PLAYERS; rel++) {
    const absSeat = (actor + rel) % NUM_PLAYERS;
    const bid = state.bids[absSeat];
    if (bid !== null) {
      obs[OFFSET_BIDS + rel] = bid * invMax;
      obs[OFFSET_HAS_BID + rel] = 1.0;
    }
    obs[OFFSET_TRICKS_WON + rel] = state.tricksWon[absSeat] * invMax;
  }

  const dealerRel = (state.dealer - actor + NUM_PLAYERS) % NUM_PLAYERS;
  obs[OFFSET_DEALER + dealerRel] = 1.0;

  // 8. Hand size
  obs[IDX_HAND_SIZE] = state.handSize * invMax;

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
      mask[card] = true;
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
