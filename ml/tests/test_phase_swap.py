import random
from types import SimpleNamespace

import pytest

from oh_hell import Phase
from oh_hell.evaluation import Result
from phase_swap import SplitAgent, summarize


@pytest.mark.parametrize("phase,expected", [(Phase.BIDDING, 1), (Phase.PLAYING, 42)])
def test_dispatch(phase, expected):
    bidder = SimpleNamespace(choose=lambda view, rng: 1)
    player = SimpleNamespace(choose=lambda view, rng: 42)
    assert SplitAgent(bidder, player).choose(SimpleNamespace(phase=phase), random.Random()) == expected


def test_paired_effects():
    def result(bid, tricks):
        score = 10 + bid if bid == tricks else 0
        return Result(score, float(score > 0), ((1, bid, tricks, score),))

    zero, one, miss = result(0, 0), result(1, 1), result(1, 0)
    report = summarize([(zero, zero, miss, one), (zero, zero, zero, zero)])
    effects = report["paired"]
    assert effects["bid_with_v2_play"]["score"]["mean"] == -5
    assert effects["play_with_v3a_bid"]["score"]["mean"] == 5.5
    assert effects["mean_bid_effect"]["score"]["mean"] == -2.25
    assert effects["mean_play_effect"]["score"]["mean"] == 2.75
    assert effects["both"]["score"]["mean"] == .5
    assert effects["interaction"]["score"]["mean"] == 5.5
    assert report["v3a_bid_relative_to_v2"]["higher"]["C"]["too_few"] == 1
    with pytest.raises(ValueError, match="affected bidding"):
        summarize([(zero, one, miss, one)] * 2)
