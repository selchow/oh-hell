/**
 * Integer card representation (0..51) mirroring ml/oh_hell/cards.py.
 *
 * cardId = suit * 13 + rank
 *   suit: 0 = Clubs (♣), 1 = Diamonds (♦), 2 = Hearts (♥), 3 = Spades (♠)
 *   rank: 0 = 2 .. 8 = 10, 9 = J, 10 = Q, 11 = K, 12 = A
 */

export const NUM_SUITS = 4;
export const NUM_RANKS = 13;
export const NUM_CARDS = 52;

export const Suit = {
  CLUBS: 0,
  DIAMONDS: 1,
  HEARTS: 2,
  SPADES: 3,
} as const;

export type SuitValue = (typeof Suit)[keyof typeof Suit];

export const SUIT_SYMBOLS: readonly string[] = ["♣", "♦", "♥", "♠"];
export const SUIT_NAMES: readonly string[] = ["Clubs", "Diamonds", "Hearts", "Spades"];
export const RANK_NAMES: readonly string[] = [
  "2",
  "3",
  "4",
  "5",
  "6",
  "7",
  "8",
  "9",
  "10",
  "J",
  "Q",
  "K",
  "A",
];

export function suitOf(card: number): SuitValue {
  return Math.floor(card / NUM_RANKS) as SuitValue;
}

export function rankOf(card: number): number {
  return card % NUM_RANKS;
}

export function isRedSuit(suit: SuitValue): boolean {
  return suit === Suit.DIAMONDS || suit === Suit.HEARTS;
}

export function cardLabel(card: number): string {
  return `${RANK_NAMES[rankOf(card)]}${SUIT_SYMBOLS[suitOf(card)]}`;
}

export function rankLabel(card: number): string {
  return RANK_NAMES[rankOf(card)];
}

export function suitSymbol(suit: SuitValue): string {
  return SUIT_SYMBOLS[suit];
}

export function createShuffledDeck(): number[] {
  const deck = Array.from({ length: NUM_CARDS }, (_, i) => i);
  for (let i = deck.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [deck[i], deck[j]] = [deck[j], deck[i]];
  }
  return deck;
}

/** Sort a hand cleanly by suit (with trump last on the right) and ascending rank. */
export function sortHandForDisplay(hand: readonly number[], trumpSuit: SuitValue): number[] {
  const suitOrder: SuitValue[] = [Suit.CLUBS, Suit.DIAMONDS, Suit.SPADES, Suit.HEARTS].filter(
    (s) => s !== trumpSuit
  );
  suitOrder.push(trumpSuit);
  const rankMap = new Map(suitOrder.map((s, idx) => [s, idx]));

  return [...hand].sort((a, b) => {
    const sDiff = (rankMap.get(suitOf(a)) ?? 0) - (rankMap.get(suitOf(b)) ?? 0);
    if (sDiff !== 0) return sDiff;
    return rankOf(a) - rankOf(b);
  });
}
