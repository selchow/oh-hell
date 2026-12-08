"""Unit tests verifying every slice of the egocentric state encoder and action mask."""

from __future__ import annotations

import numpy as np
import pytest

from oh_hell.cards import Suit, parse_card
from oh_hell.encoding import (
    ACTION_SPACE_SIZE,
    BID_ACTION_OFFSET,
    IDX_HAND_SIZE,
    IDX_PHASE,
    IDX_TRUMP_BROKEN,
    OBS_SIZE,
    SLICE_BIDS,
    SLICE_DEALER,
    SLICE_HAS_BID,
    SLICE_LEAD_SUIT,
    SLICE_MY_HAND,
    SLICE_PLAYED_CARDS,
    SLICE_TRICK_ACROSS,
    SLICE_TRICK_LEFT,
    SLICE_TRICK_RIGHT,
    SLICE_TRICKS_WON,
    SLICE_TRUMP_CARD,
    SLICE_TRUMP_SUIT,
    action_to_bid,
    action_to_card,
    apply_action,
    bid_to_action,
    card_to_action,
    encode_action_mask,
    encode_observation,
)
from oh_hell.engine import OhHellRound


def cards(*names: str) -> list[int]:
    return [parse_card(n) for n in names]


def test_action_conversions() -> None:
    assert ACTION_SPACE_SIZE == 63
    assert card_to_action(0) == 0
    assert card_to_action(51) == 51
    assert action_to_card(51) == 51
    assert bid_to_action(0) == 52
    assert bid_to_action(10) == 62
    assert action_to_bid(52) == 0
    assert action_to_bid(62) == 10


def test_bidding_observation_and_egocentric_rotation() -> None:
    # Dealer = 1 -> bidding order: 2 -> 3 -> 0 -> 1.
    # Trump card = A♠ (Spades).
    rnd = OhHellRound.from_deal(
        hands=[
            cards("2C", "3C", "4C"),  # seat 0
            cards("5C", "6C", "7C"),  # seat 1 (dealer)
            cards("8H", "9H", "10H"), # seat 2 (bids first)
            cards("JD", "QD", "KD"),  # seat 3 (bids second)
        ],
        trump_card=parse_card("AS"),
        dealer=1,
    )

    # Seat 2 bids 2, Seat 3 bids 0. Now it is Seat 0's turn to bid!
    apply_action(rnd, bid_to_action(2))
    apply_action(rnd, bid_to_action(0))
    assert rnd.current_player == 0

    obs = encode_observation(rnd)
    assert obs.shape == (OBS_SIZE,)
    assert obs.dtype == np.float32
    assert np.all((obs >= 0.0) & (obs <= 1.0))

    # Phase = bidding (0.0), trump not broken (0.0)
    assert obs[IDX_PHASE] == 0.0
    assert obs[IDX_TRUMP_BROKEN] == 0.0

    # My hand (seat 0): 2C, 3C, 4C
    hand_vec = obs[SLICE_MY_HAND]
    assert np.sum(hand_vec) == 3.0
    for c in cards("2C", "3C", "4C"):
        assert hand_vec[c] == 1.0

    # Trump suit = Spades (3), Trump card = A♠ (51)
    assert obs[SLICE_TRUMP_SUIT][int(Suit.SPADES)] == 1.0
    assert np.sum(obs[SLICE_TRUMP_SUIT]) == 1.0
    assert obs[SLICE_TRUMP_CARD][parse_card("AS")] == 1.0
    assert np.sum(obs[SLICE_TRUMP_CARD]) == 1.0

    # Relative seats from Seat 0's perspective:
    # rel 0 = Seat 0 (unbid)
    # rel 1 = Seat 1 (dealer, unbid)
    # rel 2 = Seat 2 (bid 2)
    # rel 3 = Seat 3 (bid 0)
    np.testing.assert_allclose(obs[SLICE_BIDS], [0.0, 0.0, 0.2, 0.0])
    np.testing.assert_allclose(obs[SLICE_HAS_BID], [0.0, 0.0, 1.0, 1.0])
    np.testing.assert_allclose(obs[SLICE_DEALER], [0.0, 1.0, 0.0, 0.0])
    np.testing.assert_allclose(obs[SLICE_TRICKS_WON], [0.0, 0.0, 0.0, 0.0])
    assert obs[IDX_HAND_SIZE] == pytest.approx(0.3)

    # Action mask during bidding: only bids 0..3 (actions 52..55) are legal
    mask = encode_action_mask(rnd)
    assert mask.shape == (ACTION_SPACE_SIZE,)
    assert mask.dtype == bool
    assert not np.any(mask[:BID_ACTION_OFFSET])
    expected_true = {52, 53, 54, 55}
    assert set(np.flatnonzero(mask)) == expected_true


def test_playing_observation_trick_slots_and_mask() -> None:
    # Trump is Spades (2S flipped). Dealer is 3 -> Seat 0 leads Trick 1.
    rnd = OhHellRound.from_deal(
        hands=[
            cards("5H", "AS"),  # seat 0 (cannot lead AS while trump unbroken)
            cards("KH", "3C"),  # seat 1
            cards("9S", "4C"),  # seat 2 (void in Hearts -> will trump with 9S!)
            cards("7H", "6C"),  # seat 3
        ],
        trump_card=parse_card("2S"),
        dealer=3,
    )
    for b in (1, 1, 1, 0):
        apply_action(rnd, bid_to_action(b))

    # Trick 1 lead mask for Seat 0: only 5H is legal (AS blocked by unbroken trump)
    mask0 = encode_action_mask(rnd)
    assert list(np.flatnonzero(mask0)) == [parse_card("5H")]

    # Play 5H (seat 0), KH (seat 1), 9S (seat 2 -> breaks trump!). Now Seat 3 acts.
    apply_action(rnd, card_to_action(parse_card("5H")))
    apply_action(rnd, card_to_action(parse_card("KH")))
    apply_action(rnd, card_to_action(parse_card("9S")))
    assert rnd.current_player == 3

    obs3 = encode_observation(rnd)
    assert obs3[IDX_PHASE] == 1.0
    assert obs3[IDX_TRUMP_BROKEN] == 1.0

    # Lead suit is Hearts
    assert obs3[SLICE_LEAD_SUIT][int(Suit.HEARTS)] == 1.0
    assert np.sum(obs3[SLICE_LEAD_SUIT]) == 1.0

    # From Seat 3's perspective:
    # rel 1 (Left)   = Seat 0 -> played 5H
    # rel 2 (Across) = Seat 1 -> played KH
    # rel 3 (Right)  = Seat 2 -> played 9S
    assert obs3[SLICE_TRICK_LEFT][parse_card("5H")] == 1.0
    assert obs3[SLICE_TRICK_ACROSS][parse_card("KH")] == 1.0
    assert obs3[SLICE_TRICK_RIGHT][parse_card("9S")] == 1.0
    assert np.sum(obs3[SLICE_PLAYED_CARDS]) == 0.0  # Trick 1 not completed yet

    # Seat 3 must follow Hearts -> only 7H is legal
    mask3 = encode_action_mask(rnd)
    assert list(np.flatnonzero(mask3)) == [parse_card("7H")]

    # Finish Trick 1 -> Seat 2 wins (9S) and leads Trick 2
    winner = apply_action(rnd, card_to_action(parse_card("7H")))
    assert winner == 2
    assert rnd.current_player == 2

    obs2_t2 = encode_observation(rnd)
    # Prior played cards now contain all 4 cards from Trick 1
    assert np.sum(obs2_t2[SLICE_PLAYED_CARDS]) == 4.0
    for c in cards("5H", "KH", "9S", "7H"):
        assert obs2_t2[SLICE_PLAYED_CARDS][c] == 1.0

    # Current trick & lead suit reset to all zeros for Trick 2 lead
    assert np.sum(obs2_t2[SLICE_TRICK_LEFT]) == 0.0
    assert np.sum(obs2_t2[SLICE_TRICK_ACROSS]) == 0.0
    assert np.sum(obs2_t2[SLICE_TRICK_RIGHT]) == 0.0
    assert np.sum(obs2_t2[SLICE_LEAD_SUIT]) == 0.0

    # From Seat 2's perspective, rel 0 (Me) has 1 trick won (0.1)
    np.testing.assert_allclose(obs2_t2[SLICE_TRICKS_WON], [0.1, 0.0, 0.0, 0.0])
