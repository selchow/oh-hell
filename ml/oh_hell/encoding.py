"""Egocentric state vector encoder and action mask for 4-player Oh Hell (v1).

This module defines the exact numerical contract between:
1. The Python RL training pipeline (PyTorch / MaskablePPO)
2. The exported ONNX model
3. The future TypeScript client encoder in the React web app

Action Space (63 discrete actions):
    0..51  -> Play card `card_id` (2♣ .. A♠)
    52..62 -> Place bid `action - 52` (Bid 0 .. Bid 10)

Observation Vector (339 float32 values, all scaled cleanly to [0.0, 1.0]):
Always rotated egocentrically so:
    rel 0 = Me (the acting player)
    rel 1 = Left   ((seat + 1) % 4)
    rel 2 = Across ((seat + 2) % 4)
    rel 3 = Right  ((seat + 3) % 4)
"""

from __future__ import annotations

from typing import Optional

import numpy as np

from oh_hell.cards import NUM_CARDS, NUM_SUITS
from oh_hell.engine import OhHellRound, Phase

V1_NUM_PLAYERS = 4
V1_MAX_HAND_SIZE = 10

# Action space layout: 52 card plays + 11 bids (0..10) = 63 buttons
NUM_CARD_ACTIONS = NUM_CARDS  # 52 (indices 0..51)
NUM_BID_ACTIONS = V1_MAX_HAND_SIZE + 1  # 11 (indices 52..62)
BID_ACTION_OFFSET = NUM_CARD_ACTIONS  # 52
ACTION_SPACE_SIZE = NUM_CARD_ACTIONS + NUM_BID_ACTIONS  # 63

# Observation vector slice offsets (total = 339 floats in [0.0, 1.0])
IDX_PHASE = 0  # 1 float: 0.0 = bidding, 1.0 = playing
IDX_TRUMP_BROKEN = 1  # 1 float: 0.0 / 1.0
SLICE_MY_HAND = slice(2, 54)  # 52 floats (multi-hot)
SLICE_TRUMP_SUIT = slice(54, 58)  # 4 floats (one-hot)
SLICE_TRUMP_CARD = slice(58, 110)  # 52 floats (one-hot)
SLICE_PLAYED_CARDS = slice(110, 162)  # 52 floats (multi-hot, prior tricks)
SLICE_TRICK_LEFT = slice(162, 214)  # 52 floats (one-hot, rel seat 1)
SLICE_TRICK_ACROSS = slice(214, 266)  # 52 floats (one-hot, rel seat 2)
SLICE_TRICK_RIGHT = slice(266, 318)  # 52 floats (one-hot, rel seat 3)
SLICE_LEAD_SUIT = slice(318, 322)  # 4 floats (one-hot, all 0 if leading/bidding)
SLICE_BIDS = slice(322, 326)  # 4 floats: bid / 10.0 (0.0 if not yet bid)
SLICE_HAS_BID = slice(326, 330)  # 4 floats: 1.0 if bid locked in, else 0.0
SLICE_TRICKS_WON = slice(330, 334)  # 4 floats: tricks_won / 10.0
SLICE_DEALER = slice(334, 338)  # 4 floats: one-hot relative dealer seat
IDX_HAND_SIZE = 338  # 1 float: hand_size / 10.0

OBS_SIZE = 339

_TRICK_SLICES_BY_REL = (
    None,  # rel 0 (Me) has not played yet when deciding
    SLICE_TRICK_LEFT,
    SLICE_TRICK_ACROSS,
    SLICE_TRICK_RIGHT,
)


def card_to_action(card: int) -> int:
    """Convert a card ID (0..51) to its unified action index (0..51)."""
    if not (0 <= card < NUM_CARDS):
        raise ValueError(f"Invalid card ID {card}")
    return card


def bid_to_action(bid: int) -> int:
    """Convert a bid (0..10) to its unified action index (52..62)."""
    if not (0 <= bid <= V1_MAX_HAND_SIZE):
        raise ValueError(f"Invalid bid {bid}; expected 0..{V1_MAX_HAND_SIZE}")
    return BID_ACTION_OFFSET + bid


def is_bid_action(action: int) -> bool:
    """Return True if the unified action index represents a bid (52..62)."""
    return BID_ACTION_OFFSET <= action < ACTION_SPACE_SIZE


def action_to_card(action: int) -> int:
    """Convert a card-play action index (0..51) back to a card ID."""
    if not (0 <= action < NUM_CARD_ACTIONS):
        raise ValueError(f"Action {action} is not a card-play action")
    return action


def action_to_bid(action: int) -> int:
    """Convert a bid action index (52..62) back to a bid integer (0..10)."""
    if not is_bid_action(action):
        raise ValueError(f"Action {action} is not a bid action")
    return action - BID_ACTION_OFFSET


def encode_observation(
    rnd: OhHellRound,
    seat: Optional[int] = None,
) -> np.ndarray:
    """Encode `rnd` from `seat`'s egocentric viewpoint as a float32[339] vector."""
    if rnd.num_players != V1_NUM_PLAYERS:
        raise ValueError(
            f"v1 encoder requires {V1_NUM_PLAYERS} players, got {rnd.num_players}"
        )
    if rnd.hand_size > V1_MAX_HAND_SIZE:
        raise ValueError(
            f"v1 encoder supports hand_size <= {V1_MAX_HAND_SIZE}, got {rnd.hand_size}"
        )

    if seat is None:
        seat = rnd.current_player if rnd.current_player is not None else 0

    obs = np.zeros(OBS_SIZE, dtype=np.float32)

    # 1. Phase & trump-broken flags
    obs[IDX_PHASE] = 1.0 if rnd.phase == Phase.PLAYING else 0.0
    obs[IDX_TRUMP_BROKEN] = 1.0 if rnd.trump_broken else 0.0

    # 2. My hand (multi-hot over 52 cards)
    hand_start = SLICE_MY_HAND.start
    for card in rnd.hands[seat]:
        obs[hand_start + card] = 1.0

    # 3. Trump suit (one-hot) and exact face-up trump card (one-hot)
    obs[SLICE_TRUMP_SUIT.start + int(rnd.trump_suit)] = 1.0
    obs[SLICE_TRUMP_CARD.start + rnd.trump_card] = 1.0

    # 4. Cards played in completed prior tricks (multi-hot)
    played_start = SLICE_PLAYED_CARDS.start
    for card in rnd.played_cards:
        obs[played_start + card] = 1.0

    # 5. Cards currently on the table in the active trick (by relative seat 1, 2, 3)
    for player, card in rnd.current_trick:
        rel = (player - seat) % V1_NUM_PLAYERS
        trick_slice = _TRICK_SLICES_BY_REL[rel]
        if trick_slice is not None:
            obs[trick_slice.start + card] = 1.0

    # 6. Lead suit of current trick (all zeros if leading or bidding)
    if rnd.lead_suit is not None:
        obs[SLICE_LEAD_SUIT.start + int(rnd.lead_suit)] = 1.0

    # 7. Seat-relative bids, has-bid flags, tricks won, and dealer indicator
    inv_max = 1.0 / float(V1_MAX_HAND_SIZE)
    for rel in range(V1_NUM_PLAYERS):
        abs_seat = (seat + rel) % V1_NUM_PLAYERS
        bid = rnd.bids[abs_seat]
        if bid is not None:
            obs[SLICE_BIDS.start + rel] = bid * inv_max
            obs[SLICE_HAS_BID.start + rel] = 1.0
        obs[SLICE_TRICKS_WON.start + rel] = rnd.tricks_won[abs_seat] * inv_max

    dealer_rel = (rnd.dealer - seat) % V1_NUM_PLAYERS
    obs[SLICE_DEALER.start + dealer_rel] = 1.0

    # 8. Round hand size
    obs[IDX_HAND_SIZE] = rnd.hand_size * inv_max

    return obs


def encode_action_mask(
    rnd: OhHellRound,
    seat: Optional[int] = None,
) -> np.ndarray:
    """Return a bool[63] action mask where True indicates a legal action."""
    mask = np.zeros(ACTION_SPACE_SIZE, dtype=bool)
    if rnd.phase == Phase.BIDDING:
        for bid in rnd.legal_bids(seat):
            mask[BID_ACTION_OFFSET + bid] = True
    elif rnd.phase == Phase.PLAYING:
        for card in rnd.legal_cards(seat):
            mask[card] = True
    return mask


def apply_action(rnd: OhHellRound, action: int) -> Optional[int]:
    """Apply a unified action index (0..62) to `rnd`.

    Returns the trick winner if a card play completed a trick, else None.
    """
    if is_bid_action(action):
        rnd.place_bid(action_to_bid(action))
        return None
    return rnd.play_card(action_to_card(action))
