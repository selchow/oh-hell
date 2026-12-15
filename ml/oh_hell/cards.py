"""Integer card representation (0..51) for Oh Hell.

Every card in a standard 52-card deck is represented as a plain integer:

    card_id = suit * 13 + rank

where:
    suit: 0 = Clubs (♣), 1 = Diamonds (♦), 2 = Hearts (♥), 3 = Spades (♠)
    rank: 0 = 2, 1 = 3, ..., 8 = 10, 9 = J, 10 = Q, 11 = K, 12 = A (Ace high)

Using plain ints keeps the Python simulation loop fast and makes mirroring
the exact same card IDs in TypeScript (and ONNX model inputs/outputs) trivial.
"""

from __future__ import annotations

from enum import IntEnum

NUM_SUITS = 4
NUM_RANKS = 13
NUM_CARDS = NUM_SUITS * NUM_RANKS  # 52


class Suit(IntEnum):
    CLUBS = 0
    DIAMONDS = 1
    HEARTS = 2
    SPADES = 3


_CARD_SUITS = tuple(Suit(card // NUM_RANKS) for card in range(NUM_CARDS))

SUIT_SYMBOLS: tuple[str, ...] = ("♣", "♦", "♥", "♠")
SUIT_NAMES: tuple[str, ...] = ("C", "D", "H", "S")
RANK_NAMES: tuple[str, ...] = (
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
)

_RANK_LOOKUP: dict[str, int] = {name: i for i, name in enumerate(RANK_NAMES)}
_RANK_LOOKUP["T"] = 8  # Optional shorthand for 10 (e.g. "TS" -> 10♠)

_SUIT_LOOKUP: dict[str, int] = {
    "C": Suit.CLUBS,
    "♣": Suit.CLUBS,
    "D": Suit.DIAMONDS,
    "♦": Suit.DIAMONDS,
    "H": Suit.HEARTS,
    "♥": Suit.HEARTS,
    "S": Suit.SPADES,
    "♠": Suit.SPADES,
}


def make_card(rank: int, suit: int) -> int:
    """Create a card ID (0..51) from rank (0..12) and suit (0..3)."""
    if not (0 <= rank < NUM_RANKS):
        raise ValueError(f"Invalid rank {rank}; expected 0..{NUM_RANKS - 1}")
    if not (0 <= suit < NUM_SUITS):
        raise ValueError(f"Invalid suit {suit}; expected 0..{NUM_SUITS - 1}")
    return int(suit) * NUM_RANKS + int(rank)


def suit_of(card: int) -> Suit:
    """Return the Suit (0..3) of a card ID."""
    if not (0 <= card < NUM_CARDS):
        raise ValueError(f"Invalid card ID {card}; expected 0..{NUM_CARDS - 1}")
    return _CARD_SUITS[card]


def rank_of(card: int) -> int:
    """Return the rank (0=2 .. 12=A) of a card ID."""
    if not (0 <= card < NUM_CARDS):
        raise ValueError(f"Invalid card ID {card}; expected 0..{NUM_CARDS - 1}")
    return card % NUM_RANKS


def card_to_str(card: int, unicode_suit: bool = True) -> str:
    """Format a card ID into a human-readable string like 'A♠' or '10H'."""
    r = RANK_NAMES[rank_of(card)]
    s = SUIT_SYMBOLS[suit_of(card)] if unicode_suit else SUIT_NAMES[suit_of(card)]
    return f"{r}{s}"


def parse_card(text: str) -> int:
    """Parse a human-readable card string (e.g. 'AS', '10♥', '2c') into a card ID."""
    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError(f"Invalid card string: {text!r}")

    suit_char = cleaned[-1]
    rank_str = cleaned[:-1]

    if suit_char not in _SUIT_LOOKUP:
        raise ValueError(f"Unknown suit in card string: {text!r}")
    if rank_str not in _RANK_LOOKUP:
        raise ValueError(f"Unknown rank in card string: {text!r}")

    return make_card(_RANK_LOOKUP[rank_str], _SUIT_LOOKUP[suit_char])


def full_deck() -> list[int]:
    """Return a fresh ordered 52-card deck [0, 1, ..., 51]."""
    return list(range(NUM_CARDS))
