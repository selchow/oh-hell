import copy
import json
import random
from pathlib import Path

import pytest

from oh_hell import Phase, parse_card
from oh_hell.evaluation import perspective
from oh_hell.lookahead import Lookahead, analyze
from oh_hell.scenarios import replay


class First:
    def choose(self, view, rng):
        assert all(not hand for i, hand in enumerate(view.hands) if i != view.current_player)
        return 0 if view.phase == Phase.BIDDING else view.legal_cards()[0]


def test_public_analysis():
    cases = json.loads((Path(__file__).parents[1] / "scenarios.json").read_text())
    for case in cases[-2:]:
        rnd = replay(case)
        before = copy.deepcopy(rnd.hands)
        counts = analyze(rnd, First(), First(), 16, random.Random(12))
        assert counts == analyze(perspective(rnd), First(), First(), 16, random.Random(12))
        assert rnd.hands == before
        assert set(counts) == set(rnd.legal_cards())
        if case.get("expected") == "2S":
            assert counts[parse_card("2S")] == 16


def test_bypass_and_tie(monkeypatch):
    case = dict(hands=[["2H","3H"],["2D","3D"],["4D","6D"],["5D","7D"]],
                dealer=3, trump="AH", bids=[], plays=[])
    rng = random.Random(123)
    agent = Lookahead(First(), First())
    view = perspective(replay(case))
    assert agent.choose(view, rng) == 0
    with pytest.raises(ValueError):
        analyze(view, First(), First(), 16, rng)
    view = perspective(replay(dict(case, bids=[1]*4)))
    assert len(view.legal_cards()) == 2
    monkeypatch.setattr("oh_hell.lookahead.analyze",
                        lambda *_: dict.fromkeys(reversed(view.legal_cards()), 5))
    assert agent.choose(view, rng) == view.legal_cards()[0]
    assert (agent.searches, agent.changes) == (1, 0)
