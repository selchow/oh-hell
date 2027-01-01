import random

from evaluate_high_bids import Higher, sample, strength
from oh_hell import OhHellRound
from oh_hell.evaluation import perspective


def test_trump_ace_counts_once_and_draws_are_hidden():
    hand = [0, 1, 2, 12, 15, 25, 30, 40]
    assert strength(hand, 4) == 5
    deal = sample(hand, 4, random.Random(7))
    assert len(set(sum(deal, []) + [4])) == 33
    view = perspective(OhHellRound.from_deal(deal, 4))
    assert view.hands == [[], hand, [], []]
    assert Higher(None).choose(view, None) == 4


def test_higher_bid_thresholds():
    class Default:
        def choose(self, view, rng):
            return 1

    for hand, expected in [([0, 1, 2, 3, 5, 6, 7], 1),
                           ([0, 1, 2, 3, 14, 15, 16, 17], 1),
                           ([0, 1, 2, 3, 5, 6, 7, 8], 5)]:
        rnd = OhHellRound.from_deal(sample(hand, 4, random.Random(8)), 4)
        assert Higher(Default()).choose(perspective(rnd), None) == expected
