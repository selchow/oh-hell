"""Unit tests verifying v2 suit-canonical encoding, strategic features, and action masks."""

from __future__ import annotations

import numpy as np
import pytest

from oh_hell.cards import Suit, make_card, parse_card, rank_of, suit_of
from oh_hell.encoding import (
    ACTION_SPACE_SIZE,
    BID_ACTION_OFFSET,
    IDX_ACTING_LAST,
    IDX_CAN_BEAT_TRICK,
    IDX_HAND_SIZE,
    IDX_MY_HIGH_TRUMPS,
    IDX_MY_OFFSUIT_ACES,
    IDX_MY_TRUMP_COUNT,
    IDX_PHASE,
    IDX_TABLE_OVER_UNDER,
    IDX_TRICK_PROGRESS,
    IDX_TRICKS_REMAINING,
    IDX_TRUMP_BROKEN,
    IDX_WINNING_IS_TRUMP,
    IDX_WINNING_RANK,
    OBS_SIZE,
    SLICE_AT_OR_OVER_BID,
    SLICE_BEATS_TRICK,
    SLICE_BIDS,
    SLICE_BOSS_CARDS,
    SLICE_BUSTED,
    SLICE_DEALER,
    SLICE_HAS_BID,
    SLICE_LEAD_SUIT,
    SLICE_MY_HAND,
    SLICE_PLAYED_CARDS,
    SLICE_TRICK_ACROSS,
    SLICE_TRICK_LEFT,
    SLICE_TRICK_RIGHT,
    SLICE_TRICKS_NEEDED,
    SLICE_TRICKS_WON,
    SLICE_TRUMP_CARD,
    action_to_bid,
    action_to_card,
    apply_action,
    bid_to_action,
    canon_suit,
    canon_to_card,
    card_to_action,
    card_to_canon,
    encode_action_mask,
    encode_observation,
)
from oh_hell.engine import OhHellRound


def cards(*names: str) -> list[int]:
    return [parse_card(n) for n in names]


def test_suit_canonicalization_roundtrip() -> None:
    assert ACTION_SPACE_SIZE == 63
    assert OBS_SIZE == 463

    for trump in Suit:
        for card in range(52):
            c = card_to_canon(card, trump)
            assert 0 <= c < 52
            if suit_of(card) == trump:
                assert 0 <= c < 13  # Trump is ALWAYS canonical suit 0!
            assert canon_to_card(c, trump) == card
            assert action_to_card(card_to_action(card, trump), trump) == card

    assert bid_to_action(0) == 52
    assert bid_to_action(10) == 62
    assert action_to_bid(52) == 0
    assert action_to_bid(62) == 10


def test_suit_rotation_invariance() -> None:
    """Rotating all 4 suits cyclically must produce the EXACT same observation & mask."""
    base_hands = [
        cards("AS", "KH", "4C"),
        cards("QS", "9H", "5C"),
        cards("2S", "JH", "6D"),
        cards("3S", "10H", "7D"),
    ]
    base_trump = parse_card("KS")

    def rotate_card(card: int, shift: int) -> int:
        return make_card(rank_of(card), (int(suit_of(card)) + shift) % 4)

    ref_obs = None
    ref_mask = None
    for shift in range(4):
        rotated_hands = [[rotate_card(c, shift) for c in h] for h in base_hands]
        rotated_trump = rotate_card(base_trump, shift)
        rnd = OhHellRound.from_deal(rotated_hands, trump_card=rotated_trump, dealer=2)
        apply_action(rnd, bid_to_action(2))
        apply_action(rnd, bid_to_action(1))
        apply_action(rnd, bid_to_action(0))
        apply_action(rnd, bid_to_action(1))
        # Lead KH (rotated)
        lead_action = card_to_action(rotate_card(parse_card("KH"), shift), rnd.trump_suit)
        # Wait: dealer=2 -> seat 3 leads first! Play seat 3's rotated 10H:
        s3_action = card_to_action(rotate_card(parse_card("10H"), shift), rnd.trump_suit)
        apply_action(rnd, s3_action)

        obs = encode_observation(rnd)
        mask = encode_action_mask(rnd)
        if ref_obs is None:
            ref_obs = obs
            ref_mask = mask
        else:
            np.testing.assert_allclose(obs, ref_obs, atol=1e-6)
            np.testing.assert_array_equal(mask, ref_mask)


def test_bidding_observation_boss_cards_and_summary_features() -> None:
    # Dealer = 1 -> bidding order: 2 -> 3 -> 0 -> 1.
    # Trump card = A♠ (Spades). Because A♠ is face-up, K♠ in Seat 0's hand IS BOSS!
    rnd = OhHellRound.from_deal(
        hands=[
            cards("KS", "AH", "2C"),  # seat 0: 1 high trump (boss!), 1 off-suit Ace, void in Diamonds
            cards("5C", "6C", "7C"),  # seat 1 (dealer)
            cards("8H", "9H", "10H"),  # seat 2 (bids first)
            cards("JD", "QD", "KD"),  # seat 3 (bids second)
        ],
        trump_card=parse_card("AS"),
        dealer=1,
    )

    apply_action(rnd, bid_to_action(2))  # seat 2
    apply_action(rnd, bid_to_action(0))  # seat 3
    assert rnd.current_player == 0

    obs = encode_observation(rnd)
    assert obs.shape == (OBS_SIZE,)
    assert obs.dtype == np.float32
    assert np.all((obs >= -1.0) & (obs <= 1.0))

    assert obs[IDX_PHASE] == 0.0
    assert obs[IDX_TRUMP_BROKEN] == 0.0

    # Flipped trump card A♠ maps to canonical index 12 (Suit 0, Rank 12)
    assert obs[SLICE_TRUMP_CARD][12] == 1.0
    assert np.sum(obs[SLICE_TRUMP_CARD]) == 1.0

    # Boss cards in Seat 0's hand: K♠ (boss because A♠ is flipped!) and A♥ (highest Heart)
    ks_canon = card_to_canon(parse_card("KS"), Suit.SPADES)
    ah_canon = card_to_canon(parse_card("AH"), Suit.SPADES)
    c2_canon = card_to_canon(parse_card("2C"), Suit.SPADES)
    assert obs[SLICE_BOSS_CARDS][ks_canon] == 1.0
    assert obs[SLICE_BOSS_CARDS][ah_canon] == 1.0
    assert obs[SLICE_BOSS_CARDS][c2_canon] == 0.0

    # Hand summary scalars
    assert obs[IDX_MY_TRUMP_COUNT] == pytest.approx(0.1)
    assert obs[IDX_MY_HIGH_TRUMPS] == pytest.approx(0.25)
    assert obs[IDX_MY_OFFSUIT_ACES] == pytest.approx(1.0 / 3.0)

    # Bids & strategic status from Seat 0: rel 0=unbid, 1=dealer unbid, 2=bid 2, 3=bid 0
    np.testing.assert_allclose(obs[SLICE_BIDS], [0.0, 0.0, 0.2, 0.0])
    np.testing.assert_allclose(obs[SLICE_HAS_BID], [0.0, 0.0, 1.0, 1.0])
    np.testing.assert_allclose(obs[SLICE_TRICKS_NEEDED], [0.0, 0.0, 0.2, 0.0])
    np.testing.assert_allclose(obs[SLICE_AT_OR_OVER_BID], [0.0, 0.0, 0.0, 1.0])
    np.testing.assert_allclose(obs[SLICE_BUSTED], [0.0, 0.0, 0.0, 0.0])
    np.testing.assert_allclose(obs[SLICE_DEALER], [0.0, 1.0, 0.0, 0.0])

    assert obs[IDX_HAND_SIZE] == pytest.approx(0.3)
    assert obs[IDX_TRICKS_REMAINING] == pytest.approx(0.3)
    # Placed bids sum = 2, hand_size = 3 -> (2 - 3) / 10 = -0.1
    assert obs[IDX_TABLE_OVER_UNDER] == pytest.approx(-0.1)

    mask = encode_action_mask(rnd)
    assert set(np.flatnonzero(mask)) == {52, 53, 54, 55}


def test_playing_beats_trick_acting_last_and_busted_flags() -> None:
    # Trump is Spades (2S flipped). Dealer is 3 -> Seat 0 leads Trick 1.
    rnd = OhHellRound.from_deal(
        hands=[
            cards("5H", "AS"),  # seat 0
            cards("KH", "3C"),  # seat 1
            cards("9S", "4C"),  # seat 2 (void in Hearts -> trumps with 9S)
            cards("7H", "AH"),  # seat 3 (must follow Hearts; neither beats 9S trump!)
        ],
        trump_card=parse_card("2S"),
        dealer=3,
    )
    for b in (1, 1, 0, 1):
        apply_action(rnd, bid_to_action(b))

    apply_action(rnd, card_to_action(parse_card("5H"), Suit.SPADES))
    apply_action(rnd, card_to_action(parse_card("KH"), Suit.SPADES))
    apply_action(rnd, card_to_action(parse_card("9S"), Suit.SPADES))
    assert rnd.current_player == 3

    obs3 = encode_observation(rnd)
    assert obs3[IDX_PHASE] == 1.0
    assert obs3[IDX_TRUMP_BROKEN] == 1.0
    assert obs3[IDX_TRICK_PROGRESS] == pytest.approx(1.0)
    assert obs3[IDX_ACTING_LAST] == 1.0
    assert obs3[IDX_WINNING_IS_TRUMP] == 1.0
    assert obs3[IDX_WINNING_RANK] == pytest.approx((rank_of(parse_card("9S")) + 1) / 13.0)

    # Seat 3 only has Hearts (7H, AH), and 9S trump is winning -> CANNOT beat trick!
    assert obs3[IDX_CAN_BEAT_TRICK] == 0.0
    assert np.sum(obs3[SLICE_BEATS_TRICK]) == 0.0

    # Lead suit Hearts mapped to canonical suit
    assert obs3[SLICE_LEAD_SUIT][canon_suit(Suit.HEARTS, Suit.SPADES)] == 1.0

    # Relative trick cards from Seat 3: Left=Seat 0 (5H), Across=Seat 1 (KH), Right=Seat 2 (9S)
    assert obs3[SLICE_TRICK_LEFT][card_to_canon(parse_card("5H"), Suit.SPADES)] == 1.0
    assert obs3[SLICE_TRICK_ACROSS][card_to_canon(parse_card("KH"), Suit.SPADES)] == 1.0
    assert obs3[SLICE_TRICK_RIGHT][card_to_canon(parse_card("9S"), Suit.SPADES)] == 1.0

    # Finish Trick 1 -> Seat 2 (who bid 0!) wins -> Seat 2 is now BUSTED!
    winner = apply_action(rnd, card_to_action(parse_card("7H"), Suit.SPADES))
    assert winner == 2

    obs2 = encode_observation(rnd)
    assert np.sum(obs2[SLICE_PLAYED_CARDS]) == 4.0
    assert obs2[IDX_TRICKS_REMAINING] == pytest.approx(0.1)
    assert obs2[SLICE_TRICKS_WON][0] == pytest.approx(0.1)
    assert obs2[SLICE_TRICKS_NEEDED][0] == pytest.approx(-0.1)  # bid 0 - won 1 = -1
    assert obs2[SLICE_AT_OR_OVER_BID][0] == 1.0
    assert obs2[SLICE_BUSTED][0] == 1.0


def test_boss_mask_matches_visible_higher_cards_throughout_play():
    import random
    from oh_hell.engine import Phase

    rng = random.Random(1201)
    for size in range(1, 11):
        rnd = OhHellRound(hand_size=size, dealer=size % 4, rng=rng)
        while rnd.phase != Phase.ROUND_OVER:
            hand = rnd.hands[rnd.current_player]
            known = set(hand) | set(rnd.played_cards) | {rnd.trump_card}
            known.update(c for _, c in rnd.current_trick)
            expected = set()
            for card in hand:
                higher = range(card + 1, (suit_of(card) + 1) * 13)
                if all(other in known for other in higher):
                    expected.add(card_to_canon(card, rnd.trump_suit))
            obs = encode_observation(rnd, include_voids=True)
            assert set(np.flatnonzero(obs[SLICE_BOSS_CARDS])) == expected
            if rnd.phase == Phase.BIDDING:
                rnd.place_bid(rng.choice(rnd.legal_bids()))
            else:
                rnd.play_card(rng.choice(rnd.legal_cards()))
