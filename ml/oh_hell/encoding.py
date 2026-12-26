"""v2 Egocentric + Suit-Canonical state vector encoder and action mask (4-player Oh Hell).

Key v2 upgrades over v1:
1. Suit Canonicalization: All 4 suits are cyclically rotated so Trump is ALWAYS
   canonical suit 0 (`canon_suit = (suit - trump_suit) % 4`) across both inputs
   and card actions, cutting the symmetry space by 4x.
2. Strategic Public Features: Explicit `tricks_needed`, `at_or_over_bid`,
   `busted`, `tricks_remaining`, `table_over_under_bid`, `acting_last`,
   current-trick winner info, and hand summary counts.
3. Public Card-Counting Masks:
   - `SLICE_BEATS_TRICK`: legal cards in hand that currently beat the table.
   - `SLICE_BOSS_CARDS`: cards in hand with no higher unplayed card remaining
     in opponents' hands (computed strictly from public dead cards + own hand).

Action Space (63 discrete canonical actions):
    0..51  -> Play canonical card `canon_card` (0..12 = Trump 2..A; 13..51 = off-suits)
    52..62 -> Place bid `action - 52` (Bid 0 .. Bid 10)

Observation Vector (463 float32 values, all cleanly bounded in [-1.0, 1.0]).
"""

from __future__ import annotations

from typing import Optional

import numpy as np

from oh_hell.cards import NUM_CARDS, NUM_RANKS, NUM_SUITS, Suit, rank_of, suit_of
from oh_hell.engine import OhHellRound, Phase

V1_NUM_PLAYERS = 4
V1_MAX_HAND_SIZE = 10

# Action space layout: 52 canonical card plays + 11 bids (0..10) = 63 buttons
NUM_CARD_ACTIONS = NUM_CARDS  # 52 (indices 0..51)
NUM_BID_ACTIONS = V1_MAX_HAND_SIZE + 1  # 11 (indices 52..62)
BID_ACTION_OFFSET = NUM_CARD_ACTIONS  # 52
ACTION_SPACE_SIZE = NUM_CARD_ACTIONS + NUM_BID_ACTIONS  # 63

# Observation vector slice offsets (total = 463 floats in [-1.0, 1.0])
IDX_PHASE = 0  # 1 float: 0.0 = bidding, 1.0 = playing
IDX_TRUMP_BROKEN = 1  # 1 float: 0.0 / 1.0
SLICE_MY_HAND = slice(2, 54)  # 52 floats (canonical multi-hot; 0..12 = Trump)
SLICE_TRUMP_CARD = slice(54, 106)  # 52 floats (canonical one-hot; always in 0..12)
SLICE_PLAYED_CARDS = slice(106, 158)  # 52 floats (canonical multi-hot, prior tricks)
SLICE_TRICK_LEFT = slice(158, 210)  # 52 floats (canonical one-hot, rel seat 1)
SLICE_TRICK_ACROSS = slice(210, 262)  # 52 floats (canonical one-hot, rel seat 2)
SLICE_TRICK_RIGHT = slice(262, 314)  # 52 floats (canonical one-hot, rel seat 3)
SLICE_BEATS_TRICK = slice(314, 366)  # 52 floats (legal cards that beat current trick)
SLICE_BOSS_CARDS = slice(366, 418)  # 52 floats (cards in hand that are highest remaining in suit)
SLICE_LEAD_SUIT = slice(418, 422)  # 4 floats (canonical one-hot; 0 = trump led)
SLICE_BIDS = slice(422, 426)  # 4 floats: bid / 10.0 (0.0 if unbid)
SLICE_HAS_BID = slice(426, 430)  # 4 floats: 1.0 if bid locked in
SLICE_TRICKS_WON = slice(430, 434)  # 4 floats: tricks_won / 10.0
SLICE_TRICKS_NEEDED = slice(434, 438)  # 4 floats: (bid - tricks_won) / 10.0 if has_bid else 0.0
SLICE_AT_OR_OVER_BID = slice(438, 442)  # 4 floats: 1.0 if has_bid and tricks_won >= bid
SLICE_BUSTED = slice(442, 446)  # 4 floats: 1.0 if has_bid and tricks_won > bid
SLICE_DEALER = slice(446, 450)  # 4 floats: one-hot relative dealer seat

IDX_HAND_SIZE = 450  # hand_size / 10.0
IDX_TRICKS_REMAINING = 451  # (hand_size - completed_tricks) / 10.0
IDX_TABLE_OVER_UNDER = 452  # clip((sum_placed_bids - hand_size) / 10.0, -1.0, 1.0)
IDX_TRICK_PROGRESS = 453  # len(current_trick) / 3.0
IDX_ACTING_LAST = 454  # 1.0 if playing and len(current_trick) == 3
IDX_WINNING_IS_TRUMP = 455  # 1.0 if current trick non-empty and winning card is trump
IDX_WINNING_RANK = 456  # (winning_rank + 1) / 13.0 if current trick non-empty else 0.0
IDX_MY_TRUMP_COUNT = 457  # (# trump cards in my hand) / 10.0
IDX_MY_HIGH_TRUMPS = 458  # (# trumps with rank >= J) / 4.0
IDX_MY_OFFSUIT_ACES = 459  # (# non-trump Aces in hand) / 3.0
IDX_MY_OFFSUIT_KINGS = 460  # (# non-trump Kings in hand) / 3.0
IDX_MY_VOID_SUITS = 461  # (# non-trump suits with 0 cards in hand) / 3.0
IDX_CAN_BEAT_TRICK = 462  # 1.0 if leading or at least one legal card beats current trick

OBS_SIZE = 463
VOID_OBS_SIZE = OBS_SIZE + (V1_NUM_PLAYERS - 1) * NUM_SUITS

SLICE_HIGHER = slice(VOID_OBS_SIZE, VOID_OBS_SIZE + NUM_CARDS)
SLICE_LOWER = slice(SLICE_HIGHER.stop, SLICE_HIGHER.stop + NUM_CARDS)
COUNT_OBS_SIZE = SLICE_LOWER.stop
HISTORY_OBS_SIZE = VOID_OBS_SIZE + (V1_NUM_PLAYERS - 1) * NUM_CARDS


def observation_size(include_voids=False, include_counts=False, include_history=False):
    if include_history:
        if include_counts:
            raise ValueError("History and counts are separate experiments")
        return HISTORY_OBS_SIZE
    if include_counts:
        return COUNT_OBS_SIZE
    return VOID_OBS_SIZE if include_voids else OBS_SIZE


_TRICK_SLICES_BY_REL = (
    None,
    SLICE_TRICK_LEFT,
    SLICE_TRICK_ACROSS,
    SLICE_TRICK_RIGHT,
)


# ----------------------------------------------------------------------
# Suit canonicalization helpers (Trump is always canonical suit 0)
# ----------------------------------------------------------------------


def canon_suit(suit: int, trump_suit: int) -> int:
    """Rotate `suit` so `trump_suit` maps to 0."""
    return (int(suit) - int(trump_suit)) % NUM_SUITS


def real_suit(c_suit: int, trump_suit: int) -> Suit:
    """Invert `canon_suit` back to the real table Suit."""
    return Suit((int(c_suit) + int(trump_suit)) % NUM_SUITS)


def card_to_canon(card: int, trump_suit: int) -> int:
    """Map a real card ID (0..51) to its trump-canonical card ID (0..51)."""
    return canon_suit(suit_of(card), trump_suit) * NUM_RANKS + rank_of(card)


# One lookup per card instead of recomputing the same four suit rotations.
_CANON = tuple(
    tuple(card_to_canon(card, trump) for card in range(NUM_CARDS))
    for trump in range(NUM_SUITS)
)
_CARD_BITS = tuple(1 << card for card in range(NUM_CARDS))
_HIGHER = tuple(
    sum(_CARD_BITS[h] for h in range(card + 1, (card // NUM_RANKS + 1) * NUM_RANKS))
    for card in range(NUM_CARDS)
)


_LOWER = tuple(
    ((1 << (card % NUM_RANKS)) - 1) << (card - card % NUM_RANKS)
    for card in range(NUM_CARDS)
)
_NORMALIZED = tuple(n / (NUM_RANKS - 1) for n in range(NUM_RANKS))


def canon_to_card(canon_card: int, trump_suit: int) -> int:
    """Map a trump-canonical card ID (0..51) back to its real table card ID."""
    c_suit = canon_card // NUM_RANKS
    rank = canon_card % NUM_RANKS
    return int(real_suit(c_suit, trump_suit)) * NUM_RANKS + rank


# ----------------------------------------------------------------------
# Action index conversions
# ----------------------------------------------------------------------


def card_to_action(card: int, trump_suit: int) -> int:
    """Convert a real card ID (0..51) to its canonical action index (0..51)."""
    if not (0 <= card < NUM_CARDS):
        raise ValueError(f"Invalid card ID {card}")
    return card_to_canon(card, trump_suit)


def bid_to_action(bid: int) -> int:
    """Convert a bid (0..10) to its unified action index (52..62)."""
    if not (0 <= bid <= V1_MAX_HAND_SIZE):
        raise ValueError(f"Invalid bid {bid}; expected 0..{V1_MAX_HAND_SIZE}")
    return BID_ACTION_OFFSET + bid


def is_bid_action(action: int) -> bool:
    """Return True if the unified action index represents a bid (52..62)."""
    return BID_ACTION_OFFSET <= action < ACTION_SPACE_SIZE


def action_to_card(action: int, trump_suit: int) -> int:
    """Convert a canonical card-play action index (0..51) back to a real card ID."""
    if not (0 <= action < NUM_CARD_ACTIONS):
        raise ValueError(f"Action {action} is not a card-play action")
    return canon_to_card(action, trump_suit)


def action_to_bid(action: int) -> int:
    """Convert a bid action index (52..62) back to a bid integer (0..10)."""
    if not is_bid_action(action):
        raise ValueError(f"Action {action} is not a bid action")
    return action - BID_ACTION_OFFSET


def _current_trick_winner_card(rnd: OhHellRound) -> Optional[int]:
    """Return the currently winning card ID on the table, or None if trick is empty."""
    if not rnd.current_trick or rnd.lead_suit is None:
        return None

    best_card = rnd.current_trick[0][1]
    best_is_trump = suit_of(best_card) == rnd.trump_suit
    best_rank = rank_of(best_card)

    for _, card in rnd.current_trick[1:]:
        s = suit_of(card)
        r = rank_of(card)
        is_trump = s == rnd.trump_suit
        if is_trump:
            if not best_is_trump or r > best_rank:
                best_card = card
                best_is_trump = True
                best_rank = r
        elif not best_is_trump and s == rnd.lead_suit and r > best_rank:
            best_card = card
            best_rank = r

    return best_card


def _card_beats(card: int, best_card: int, lead_suit: Suit, trump_suit: Suit) -> bool:
    """Return True if playing `card` would beat `best_card` in the current trick."""
    s = suit_of(card)
    r = rank_of(card)
    best_is_trump = suit_of(best_card) == trump_suit
    best_rank = rank_of(best_card)

    if s == trump_suit:
        return (not best_is_trump) or (r > best_rank)
    if not best_is_trump and s == lead_suit:
        return r > best_rank
    return False


# ----------------------------------------------------------------------
# Observation & action-mask encoders
# ----------------------------------------------------------------------


def opponent_voids(rnd: OhHellRound, seat: int) -> np.ndarray:
    """Public failures to follow suit, clockwise from left, trump column first.

    Zero means unknown, never a claim that the opponent holds the suit.
    """
    flags = np.zeros((rnd.num_players - 1, NUM_SUITS), dtype=np.float32)

    _fill_voids(rnd, seat, flags)
    return flags


def _fill_voids(rnd: OhHellRound, seat: int, flags: np.ndarray) -> None:
    """Write public voids into a zero-initialized array or observation view."""
    def observe(plays, lead):
        for player, card in plays:
            if player != seat and suit_of(card) != lead:
                row = (player - seat) % rnd.num_players - 1
                flags[row, canon_suit(lead, rnd.trump_suit)] = 1

    for trick in rnd.completed_tricks:
        observe(trick.plays, trick.lead_suit)
    if rnd.lead_suit is not None:
        observe(rnd.current_trick, rnd.lead_suit)


def encode_observation(
    rnd: OhHellRound,
    seat: Optional[int] = None,
    *, include_voids: bool = False, include_counts: bool = False, include_history: bool = False,
) -> np.ndarray:
    """Both counts and opponent history extend the V3-A void prefix."""
    if rnd.num_players != V1_NUM_PLAYERS:
        raise ValueError(
            f"v2 encoder requires {V1_NUM_PLAYERS} players, got {rnd.num_players}"
        )
    if rnd.hand_size > V1_MAX_HAND_SIZE:
        raise ValueError(
            f"v2 encoder supports hand_size <= {V1_MAX_HAND_SIZE}, got {rnd.hand_size}"
        )

    if seat is None:
        seat = rnd.current_player if rnd.current_player is not None else 0

    trump_suit = rnd.trump_suit
    obs = np.zeros(observation_size(include_voids, include_counts, include_history), dtype=np.float32)
    canon = _CANON[trump_suit]
    known = _CARD_BITS[rnd.trump_card]

    # 1. Phase & trump-broken flags
    is_playing = rnd.phase == Phase.PLAYING
    obs[IDX_PHASE] = 1.0 if is_playing else 0.0
    obs[IDX_TRUMP_BROKEN] = 1.0 if rnd.trump_broken else 0.0

    # 2. My hand (canonical multi-hot) + hand summary counters
    my_hand = rnd.hands[seat]
    hand_start = SLICE_MY_HAND.start
    trump_count = 0
    high_trump_count = 0
    offsuit_aces = 0
    offsuit_kings = 0
    suit_counts = [0, 0, 0, 0]

    for card in my_hand:
        known |= _CARD_BITS[card]
        c_card = canon[card]
        obs[hand_start + c_card] = 1.0
        s = suit_of(card)
        r = rank_of(card)
        suit_counts[int(s)] += 1
        if s == trump_suit:
            trump_count += 1
            if r >= 9:  # J, Q, K, A
                high_trump_count += 1
        else:
            if r == 12:
                offsuit_aces += 1
            elif r == 11:
                offsuit_kings += 1

    void_non_trump = sum(
        1 for s in range(NUM_SUITS) if s != int(trump_suit) and suit_counts[s] == 0
    )

    # 3. Exact face-up trump card (always canonical suit 0, i.e., indices 0..12)
    obs[SLICE_TRUMP_CARD.start + canon[rnd.trump_card]] = 1.0

    # 4. Prior completed-trick played cards (canonical multi-hot)
    played_start = SLICE_PLAYED_CARDS.start
    for card in rnd.played_cards:
        known |= _CARD_BITS[card]
        obs[played_start + canon[card]] = 1.0

    # The existing played set includes our cards too. Only add the three
    # opponents, in the same relative seat order as the current trick.
    if include_history:
        for trick in rnd.completed_tricks:
            for player, card in trick.plays:
                relative = (player - seat) % V1_NUM_PLAYERS
                if relative:
                    obs[VOID_OBS_SIZE + (relative - 1) * NUM_CARDS + canon[card]] = 1.0

    # 5. Current trick cards by relative seat 1..3 (canonical one-hot)
    for player, card in rnd.current_trick:
        known |= _CARD_BITS[card]
        rel = (player - seat) % V1_NUM_PLAYERS
        trick_slice = _TRICK_SLICES_BY_REL[rel]
        if trick_slice is not None:
            obs[trick_slice.start + canon[card]] = 1.0

    # 6. Public card-counting: which cards in my hand are "boss" (no higher unplayed card out)
    boss_start = SLICE_BOSS_CARDS.start
    for card in my_hand:
        # Every higher card of this suit must be public or in our hand.
        higher = _HIGHER[card]
        if include_counts:
            index = canon[card]
            obs[SLICE_HIGHER.start + index] = _NORMALIZED[(higher & ~known).bit_count()]
            obs[SLICE_LOWER.start + index] = _NORMALIZED[(_LOWER[card] & ~known).bit_count()]
        if known & higher == higher:
            obs[boss_start + canon[card]] = 1.0

    # 7. Current trick winner + which legal cards beat the table right now
    best_card = _current_trick_winner_card(rnd)
    can_beat = False
    if is_playing:
        if best_card is None:
            can_beat = True  # Leading: any legal lead starts as winning card
        else:
            assert rnd.lead_suit is not None
            obs[IDX_WINNING_IS_TRUMP] = 1.0 if suit_of(best_card) == trump_suit else 0.0
            obs[IDX_WINNING_RANK] = (rank_of(best_card) + 1) / float(NUM_RANKS)
            beats_start = SLICE_BEATS_TRICK.start
            for card in rnd.legal_cards(seat):
                if _card_beats(card, best_card, rnd.lead_suit, trump_suit):
                    obs[beats_start + canon[card]] = 1.0
                    can_beat = True

    # 8. Lead suit (canonical one-hot)
    if rnd.lead_suit is not None:
        obs[SLICE_LEAD_SUIT.start + canon_suit(rnd.lead_suit, trump_suit)] = 1.0

    # 9. Seat-relative bids, tricks won, tricks needed, at/over bid, busted, dealer
    inv_max = 1.0 / float(V1_MAX_HAND_SIZE)
    sum_placed_bids = 0
    for rel in range(V1_NUM_PLAYERS):
        abs_seat = (seat + rel) % V1_NUM_PLAYERS
        bid = rnd.bids[abs_seat]
        won = rnd.tricks_won[abs_seat]
        obs[SLICE_TRICKS_WON.start + rel] = won * inv_max
        if bid is not None:
            sum_placed_bids += bid
            obs[SLICE_BIDS.start + rel] = bid * inv_max
            obs[SLICE_HAS_BID.start + rel] = 1.0
            obs[SLICE_TRICKS_NEEDED.start + rel] = (bid - won) * inv_max
            if won >= bid:
                obs[SLICE_AT_OR_OVER_BID.start + rel] = 1.0
            if won > bid:
                obs[SLICE_BUSTED.start + rel] = 1.0

    dealer_rel = (rnd.dealer - seat) % V1_NUM_PLAYERS
    obs[SLICE_DEALER.start + dealer_rel] = 1.0

    # 10. Global round & hand summary scalars
    obs[IDX_HAND_SIZE] = rnd.hand_size * inv_max
    obs[IDX_TRICKS_REMAINING] = (rnd.hand_size - len(rnd.completed_tricks)) * inv_max
    over_under = (sum_placed_bids - rnd.hand_size) * inv_max
    obs[IDX_TABLE_OVER_UNDER] = max(-1.0, min(1.0, over_under))
    obs[IDX_TRICK_PROGRESS] = len(rnd.current_trick) / 3.0
    obs[IDX_ACTING_LAST] = 1.0 if (is_playing and len(rnd.current_trick) == 3) else 0.0

    obs[IDX_MY_TRUMP_COUNT] = trump_count * inv_max
    obs[IDX_MY_HIGH_TRUMPS] = high_trump_count / 4.0
    obs[IDX_MY_OFFSUIT_ACES] = offsuit_aces / 3.0
    obs[IDX_MY_OFFSUIT_KINGS] = offsuit_kings / 3.0
    obs[IDX_MY_VOID_SUITS] = void_non_trump / 3.0
    obs[IDX_CAN_BEAT_TRICK] = 1.0 if can_beat else 0.0

    if include_voids or include_counts or include_history:
        _fill_voids(rnd, seat, obs[OBS_SIZE:VOID_OBS_SIZE].reshape(-1, NUM_SUITS))
    return obs


def encode_action_mask(
    rnd: OhHellRound,
    seat: Optional[int] = None,
) -> np.ndarray:
    """Return a bool[63] canonical action mask where True indicates a legal action."""
    mask = np.zeros(ACTION_SPACE_SIZE, dtype=bool)
    if rnd.phase == Phase.BIDDING:
        for bid in rnd.legal_bids(seat):
            mask[BID_ACTION_OFFSET + bid] = True
    elif rnd.phase == Phase.PLAYING:
        canon = _CANON[rnd.trump_suit]
        for card in rnd.legal_cards(seat):
            mask[canon[card]] = True
    return mask


def apply_action(rnd: OhHellRound, action: int) -> Optional[int]:
    """Apply a canonical unified action index (0..62) to `rnd`.

    Returns the trick winner if a card play completed a trick, else None.
    """
    if is_bid_action(action):
        rnd.place_bid(action_to_bid(action))
        return None
    return rnd.play_card(action_to_card(action, rnd.trump_suit))
