"""Unit tests for the headless Oh Hell game engine (strictly verifying RULES.md)."""

from __future__ import annotations

import random
import unittest

from oh_hell.cards import (
    NUM_CARDS,
    Suit,
    card_to_str,
    full_deck,
    make_card,
    parse_card,
    rank_of,
    suit_of,
)
from oh_hell.engine import GameConfig, OhHellMatch, OhHellRound, Phase, score_bid


def cards(*names: str) -> list[int]:
    """Shorthand helper: cards('AS', '10H') -> [51, 34]."""
    return [parse_card(n) for n in names]


class TestCards(unittest.TestCase):
    def test_full_deck_roundtrip(self) -> None:
        deck = full_deck()
        self.assertEqual(len(deck), NUM_CARDS)
        self.assertEqual(len(set(deck)), NUM_CARDS)

        for card_id in deck:
            s = suit_of(card_id)
            r = rank_of(card_id)
            self.assertEqual(make_card(r, s), card_id)
            self.assertEqual(parse_card(card_to_str(card_id, unicode_suit=True)), card_id)
            self.assertEqual(parse_card(card_to_str(card_id, unicode_suit=False)), card_id)

    def test_parse_card_variants(self) -> None:
        self.assertEqual(parse_card("2C"), 0)
        self.assertEqual(parse_card("2♣"), 0)
        self.assertEqual(parse_card("as"), 51)
        self.assertEqual(parse_card("A♠"), 51)
        self.assertEqual(parse_card("10H"), parse_card("TH"))

    def test_invalid_cards_raise(self) -> None:
        with self.assertRaises(ValueError):
            make_card(-1, Suit.CLUBS)
        with self.assertRaises(ValueError):
            make_card(13, Suit.CLUBS)
        with self.assertRaises(ValueError):
            make_card(0, 4)
        with self.assertRaises(ValueError):
            suit_of(52)
        with self.assertRaises(ValueError):
            rank_of(-1)
        with self.assertRaises(ValueError):
            parse_card("1S")
        with self.assertRaises(ValueError):
            parse_card("AX")


class TestDealingAndConfig(unittest.TestCase):
    def test_random_deal_invariants(self) -> None:
        rng = random.Random(42)
        rnd = OhHellRound(hand_size=10, dealer=2, rng=rng)

        self.assertEqual(rnd.phase, Phase.BIDDING)
        self.assertEqual(rnd.current_player, 3)  # Left of dealer 2
        self.assertEqual(len(rnd.hands), 4)

        all_cards = [c for hand in rnd.hands for c in hand]
        self.assertEqual(len(all_cards), 40)
        self.assertEqual(len(set(all_cards)), 40)
        # Flipped trump card is strictly out of play.
        self.assertNotIn(rnd.trump_card, all_cards)
        self.assertEqual(rnd.trump_suit, suit_of(rnd.trump_card))

    def test_deterministic_seed(self) -> None:
        r1 = OhHellRound(hand_size=7, dealer=1, rng=random.Random(123))
        r2 = OhHellRound(hand_size=7, dealer=1, rng=random.Random(123))
        self.assertEqual(r1.hands, r2.hands)
        self.assertEqual(r1.trump_card, r2.trump_card)

    def test_from_deal_rejects_duplicate_cards(self) -> None:
        with self.assertRaises(ValueError):
            OhHellRound.from_deal(
                hands=[cards("2C"), cards("3C"), cards("4C"), cards("5C")],
                trump_card=parse_card("2C"),  # duplicates player 0's card
            )

        with self.assertRaises(ValueError):
            OhHellRound.from_deal(
                hands=[cards("2C"), cards("2C"), cards("4C"), cards("5C")],
                trump_card=parse_card("AS"),
            )

    def test_config_rejects_no_trump_card_remaining(self) -> None:
        with self.assertRaises(ValueError):
            GameConfig(num_players=4, max_hand_size=13, ladder=(13,))


class TestBidding(unittest.TestCase):
    def test_bidding_order_and_no_hook_in_v1(self) -> None:
        rnd = OhHellRound(hand_size=3, dealer=1, rng=random.Random(7))

        # Bidding starts left of dealer (seat 2 -> 3 -> 0 -> 1).
        self.assertEqual(rnd.current_player, 2)
        self.assertEqual(rnd.legal_bids(), [0, 1, 2, 3])
        rnd.place_bid(1)

        self.assertEqual(rnd.current_player, 3)
        rnd.place_bid(1)

        self.assertEqual(rnd.current_player, 0)
        rnd.place_bid(0)

        # Dealer (seat 1) bids last. Total so far = 2, hand_size = 3.
        # In v1 (no hook), dealer IS allowed to bid 1 (making sum == 3).
        self.assertEqual(rnd.current_player, 1)
        self.assertIn(1, rnd.legal_bids())
        rnd.place_bid(1)

        self.assertEqual(rnd.bids, [0, 1, 1, 1])
        self.assertEqual(rnd.phase, Phase.PLAYING)
        self.assertEqual(rnd.current_player, 2)  # Left of dealer leads Trick 1
        self.assertEqual(rnd.trick_leader, 2)

    def test_optional_dealer_hook_toggle(self) -> None:
        cfg = GameConfig(dealer_hook=True)
        rnd = OhHellRound(hand_size=3, dealer=0, config=cfg, rng=random.Random(1))

        rnd.place_bid(1)  # seat 1
        rnd.place_bid(1)  # seat 2
        rnd.place_bid(0)  # seat 3 (sum = 2, so dealer cannot bid 1)

        self.assertEqual(rnd.current_player, 0)
        self.assertEqual(rnd.legal_bids(), [0, 2, 3])
        with self.assertRaises(ValueError):
            rnd.place_bid(1)

        rnd.place_bid(2)
        self.assertEqual(rnd.phase, Phase.PLAYING)

    def test_illegal_bids_rejected(self) -> None:
        rnd = OhHellRound(hand_size=2, dealer=0, rng=random.Random(1))
        with self.assertRaises(ValueError):
            rnd.place_bid(-1)
        with self.assertRaises(ValueError):
            rnd.place_bid(3)
        with self.assertRaises(ValueError):
            rnd.play_card(rnd.hands[1][0])  # Cannot play card during bidding


class TestTrickTaking(unittest.TestCase):
    def test_follow_suit_and_led_suit_wins_over_higher_offsuit(self) -> None:
        # Trump is Spades (AS flipped). Dealer is 3 -> Seat 0 leads.
        rnd = OhHellRound.from_deal(
            hands=[
                cards("5H", "2C"),  # seat 0
                cards("KH", "3D"),  # seat 1
                cards("AD", "4C"),  # seat 2 (void in Hearts, plays Ace of Diamonds)
                cards("9H", "5C"),  # seat 3
            ],
            trump_card=parse_card("AS"),
            dealer=3,
        )
        for _ in range(4):
            rnd.place_bid(1)

        # Seat 0 leads 5H
        self.assertIsNone(rnd.play_card(parse_card("5H")))

        # Seat 1 holds KH -> MUST follow Hearts (3D is illegal)
        self.assertEqual(rnd.legal_cards(), cards("KH"))
        with self.assertRaises(ValueError):
            rnd.play_card(parse_card("3D"))
        self.assertIsNone(rnd.play_card(parse_card("KH")))

        # Seat 2 is void in Hearts -> may play AD (off-suit Ace does NOT win)
        self.assertEqual(set(rnd.legal_cards()), set(cards("AD", "4C")))
        self.assertIsNone(rnd.play_card(parse_card("AD")))

        # Seat 3 follows 9H -> Seat 1 (KH) wins the trick and leads Trick 2
        winner = rnd.play_card(parse_card("9H"))
        self.assertEqual(winner, 1)
        self.assertEqual(rnd.tricks_won, [0, 1, 0, 0])
        self.assertEqual(rnd.current_player, 1)
        self.assertEqual(rnd.trick_leader, 1)
        self.assertFalse(rnd.trump_broken)

    def test_highest_trump_wins_over_led_ace_and_lower_trump(self) -> None:
        # Trump is Spades (KS flipped). Dealer is 3 -> Seat 0 leads.
        rnd = OhHellRound.from_deal(
            hands=[
                cards("AH", "2C"),  # seat 0 leads Ace of Hearts
                cards("2S", "3D"),  # seat 1 void in Hearts, trumps with 2S
                cards("QS", "4C"),  # seat 2 void in Hearts, over-trumps with QS
                cards("KH", "5C"),  # seat 3 must follow Hearts
            ],
            trump_card=parse_card("KS"),
            dealer=3,
        )
        for _ in range(4):
            rnd.place_bid(1)

        rnd.play_card(parse_card("AH"))
        self.assertFalse(rnd.trump_broken)

        rnd.play_card(parse_card("2S"))
        self.assertTrue(rnd.trump_broken)  # Trump broken as soon as 2S is played!

        rnd.play_card(parse_card("QS"))
        winner = rnd.play_card(parse_card("KH"))

        self.assertEqual(winner, 2)  # QS beats 2S and AH
        self.assertEqual(rnd.tricks_won, [0, 0, 1, 0])


class TestBreakingTrump(unittest.TestCase):
    def test_cannot_lead_trump_until_broken_then_allowed(self) -> None:
        # Trump is Spades (2S flipped). Dealer is 3 -> Seat 0 leads.
        rnd = OhHellRound.from_deal(
            hands=[
                cards("AS", "5H"),  # seat 0 holds trump + non-trump
                cards("KS", "6D"),  # seat 1 void in Hearts -> will break trump
                cards("7H", "8C"),  # seat 2
                cards("9H", "10C"), # seat 3
            ],
            trump_card=parse_card("2S"),
            dealer=3,
        )
        for _ in range(4):
            rnd.place_bid(1)

        # Trick 1: Seat 0 CANNOT lead AS while trump is unbroken.
        self.assertEqual(rnd.legal_cards(), cards("5H"))
        with self.assertRaises(ValueError):
            rnd.play_card(parse_card("AS"))

        rnd.play_card(parse_card("5H"))
        rnd.play_card(parse_card("KS"))  # Seat 1 breaks trump!
        self.assertTrue(rnd.trump_broken)
        rnd.play_card(parse_card("7H"))
        winner = rnd.play_card(parse_card("9H"))
        self.assertEqual(winner, 1)

        # Trick 2: Seat 1 leads (only has 6D left), let's also verify a 3-card case
        # where the Trick 2 leader holds both trump and non-trump and CAN lead trump.
        rnd2 = OhHellRound.from_deal(
            hands=[
                cards("5H", "2C", "3C"),
                cards("KS", "QS", "6D"),  # wins Trick 1 by trumping, still holds QS + 6D
                cards("7H", "8C", "9C"),
                cards("10H", "JC", "QC"),
            ],
            trump_card=parse_card("2S"),
            dealer=3,
        )
        for _ in range(4):
            rnd2.place_bid(1)

        rnd2.play_card(parse_card("5H"))
        rnd2.play_card(parse_card("KS"))  # breaks trump & wins Trick 1
        rnd2.play_card(parse_card("7H"))
        self.assertEqual(rnd2.play_card(parse_card("10H")), 1)

        # Now Seat 1 leads Trick 2 and CAN lead QS because trump is broken!
        self.assertTrue(rnd2.trump_broken)
        self.assertEqual(set(rnd2.legal_cards()), set(cards("QS", "6D")))
        rnd2.play_card(parse_card("QS"))

    def test_all_trump_hand_can_lead_trump_and_breaks_it(self) -> None:
        # Trump is Spades (2S flipped). Seat 0 holds ONLY trump cards.
        rnd = OhHellRound.from_deal(
            hands=[
                cards("AS", "KS"),
                cards("3H", "4H"),
                cards("5H", "6H"),
                cards("7H", "8H"),
            ],
            trump_card=parse_card("2S"),
            dealer=3,
        )
        for _ in range(4):
            rnd.place_bid(1)

        self.assertFalse(rnd.trump_broken)
        self.assertEqual(set(rnd.legal_cards()), set(cards("AS", "KS")))
        rnd.play_card(parse_card("AS"))
        self.assertTrue(rnd.trump_broken)

    def test_one_card_round_with_trump_lead_is_legal(self) -> None:
        rnd = OhHellRound.from_deal(
            hands=[cards("AS"), cards("2H"), cards("3C"), cards("4D")],
            trump_card=parse_card("2S"),
            dealer=3,
        )
        for b in (1, 0, 0, 0):
            rnd.place_bid(b)

        self.assertEqual(rnd.legal_cards(), cards("AS"))
        rnd.play_card(parse_card("AS"))
        rnd.play_card(parse_card("2H"))
        rnd.play_card(parse_card("3C"))
        winner = rnd.play_card(parse_card("4D"))
        self.assertEqual(winner, 0)
        self.assertEqual(rnd.phase, Phase.ROUND_OVER)
        self.assertEqual(rnd.round_scores, [11, 10, 10, 10])

    def test_optional_must_break_trump_false(self) -> None:
        cfg = GameConfig(must_break_trump=False)
        rnd = OhHellRound.from_deal(
            hands=[
                cards("AS", "5H"),
                cards("3H", "6D"),
                cards("7H", "8C"),
                cards("9H", "10C"),
            ],
            trump_card=parse_card("2S"),
            dealer=3,
            config=cfg,
        )
        for _ in range(4):
            rnd.place_bid(1)

        # With must_break_trump=False, Seat 0 CAN lead AS immediately.
        self.assertEqual(set(rnd.legal_cards()), set(cards("AS", "5H")))
        rnd.play_card(parse_card("AS"))
        self.assertTrue(rnd.trump_broken)


class TestScoringAndMatch(unittest.TestCase):
    def test_score_bid_formula(self) -> None:
        self.assertEqual(score_bid(0, 0), 10)
        self.assertEqual(score_bid(3, 3), 13)
        self.assertEqual(score_bid(10, 10), 20)
        self.assertEqual(score_bid(0, 1), 0)
        self.assertEqual(score_bid(3, 2), 0)
        self.assertEqual(score_bid(3, 4), 0)

    def test_complete_two_trick_round_scoring(self) -> None:
        # Trump is Spades (2S flipped). Dealer is 3 -> Seat 0 bids/leads first.
        rnd = OhHellRound.from_deal(
            hands=[
                cards("AH", "3C"),  # wins Trick 1 (AH)
                cards("KH", "AC"),  # wins Trick 2 (AC)
                cards("QH", "2C"),  # wins 0
                cards("JH", "4C"),  # wins 0
            ],
            trump_card=parse_card("2S"),
            dealer=3,
        )
        # Bids: seat 0 bids 1 (makes -> 11), seat 1 bids 2 (misses -> 0),
        # seat 2 bids 0 (makes -> 10), seat 3 bids 1 (misses -> 0).
        for bid in (1, 2, 0, 1):
            rnd.place_bid(bid)

        # Trick 1: Hearts
        rnd.play_card(parse_card("AH"))
        rnd.play_card(parse_card("KH"))
        rnd.play_card(parse_card("QH"))
        self.assertEqual(rnd.play_card(parse_card("JH")), 0)

        # Trick 2: Seat 0 leads 3C -> Seat 1 wins with AC
        rnd.play_card(parse_card("3C"))
        rnd.play_card(parse_card("AC"))
        rnd.play_card(parse_card("2C"))
        self.assertEqual(rnd.play_card(parse_card("4C")), 1)

        self.assertEqual(rnd.phase, Phase.ROUND_OVER)
        self.assertIsNone(rnd.current_player)
        self.assertEqual(rnd.tricks_won, [1, 1, 0, 0])
        self.assertEqual(rnd.round_scores, [11, 0, 10, 0])
        self.assertEqual(len(rnd.played_cards), 8)
        self.assertEqual(len(rnd.completed_tricks), 2)

    def test_full_match_ladder_and_dealer_rotation(self) -> None:
        rng = random.Random(99)
        match = OhHellMatch(starting_dealer=2, rng=rng)

        observed_sizes: list[int] = []
        observed_dealers: list[int] = []

        while not match.is_over:
            rnd = match.current_round
            assert rnd is not None
            observed_sizes.append(rnd.hand_size)
            observed_dealers.append(rnd.dealer)

            while rnd.phase == Phase.BIDDING:
                rnd.place_bid(rng.choice(rnd.legal_bids()))
            while rnd.phase == Phase.PLAYING:
                rnd.play_card(rng.choice(rnd.legal_cards()))

            match.advance_round()

        self.assertEqual(observed_sizes, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
        self.assertEqual(observed_dealers, [2, 3, 0, 1, 2, 3, 0, 1, 2, 3])
        self.assertEqual(len(match.completed_rounds), 10)
        self.assertIsNone(match.current_round)
        self.assertTrue(len(match.winners()) >= 1)

        # Verify total_scores equals sum of every round's scores.
        expected = [
            sum(r.round_scores[seat] for r in match.completed_rounds if r.round_scores)
            for seat in range(4)
        ]
        self.assertEqual(match.total_scores, expected)


class TestStressSimulation(unittest.TestCase):
    def _simulate_matches(self, num_matches: int, config: GameConfig, seed: int) -> None:
        rng = random.Random(seed)
        for _ in range(num_matches):
            match = OhHellMatch(config=config, rng=rng)
            while not match.is_over:
                rnd = match.current_round
                assert rnd is not None
                while rnd.phase == Phase.BIDDING:
                    bids = rnd.legal_bids()
                    self.assertTrue(len(bids) > 0)
                    rnd.place_bid(rng.choice(bids))

                while rnd.phase == Phase.PLAYING:
                    legal = rnd.legal_cards()
                    self.assertTrue(len(legal) > 0)
                    rnd.play_card(rng.choice(legal))

                self.assertEqual(sum(rnd.tricks_won), rnd.hand_size)
                self.assertTrue(all(len(h) == 0 for h in rnd.hands))
                self.assertEqual(len(rnd.played_cards), config.num_players * rnd.hand_size)
                self.assertNotIn(rnd.trump_card, rnd.played_cards)
                self.assertIsNotNone(rnd.round_scores)
                match.advance_round()

            self.assertTrue(match.is_over)
            self.assertTrue(len(match.winners()) >= 1)

    def test_200_random_v1_matches(self) -> None:
        self._simulate_matches(num_matches=200, config=GameConfig(), seed=2026)

    def test_variable_player_counts_and_toggles(self) -> None:
        # Verify engine modularity for future 3p/5p and hook/break-trump configs.
        self._simulate_matches(
            num_matches=20,
            config=GameConfig(num_players=3, max_hand_size=10, dealer_hook=True),
            seed=101,
        )
        self._simulate_matches(
            num_matches=20,
            config=GameConfig(
                num_players=5,
                max_hand_size=10,
                must_break_trump=False,
                dealer_hook=True,
            ),
            seed=202,
        )


if __name__ == "__main__":
    unittest.main()
