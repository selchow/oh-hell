import json
import random
from itertools import combinations
from pathlib import Path

import pytest

from oh_hell import Phase, full_deck, parse_card, suit_of
from oh_hell.baselines import HeuristicPolicy, RandomPolicy
from oh_hell.evaluation import OnnxPolicy, V2Agent, perspective, tournament
from oh_hell.scenarios import lead_win_probability, replay, rollouts, sample_world

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "scenarios.json").read_text())


def test_paired_matches_repeat_and_match_reference():
    a = V2Agent(HeuristicPolicy())
    opponents = V2Agent(RandomPolicy())
    first = tournament({"a": a, "b": a}, opponents, 4, 42)
    assert first["a"] == first["b"]
    assert first["a"]["paired_points"]["ci95"] == [0, 0]
    assert first["a"]["rounds"]["count"] == 40
    assert first["a"] == tournament({"a": a}, opponents, 4, 42)["a"]


def test_view_is_detached_and_excludes_private_cards():
    rnd = replay(CASES[-1])
    view = perspective(rnd)
    assert view.hands == [rnd.hands[0], [], [], []]
    assert view.completed_tricks[0].plays == rnd.completed_tricks[0].plays
    view.hands[0].clear()
    view.bids.clear()
    assert len(rnd.hands[0]) == 3 and len(rnd.bids) == 4


def test_known_void_survives_resampling():
    case = dict(CASES[-1], plays=["KD", "5D", "4D", "8H", "3C", "AC"])
    view = perspective(replay(case))
    for seed in range(20):
        world = sample_world(view, random.Random(seed))
        assert world.current_trick == view.current_trick
        assert world.hands[2] == view.hands[2]
        assert all(suit_of(c) != suit_of(parse_card("KD")) for c in world.hands[0])
        assert world.completed_tricks == view.completed_tricks


@pytest.mark.parametrize("hand,flip", [("4H", "2H"), ("KH", "AH"), ("AC", "2H")])
def test_opening_formula_against_explicit_combinations(hand, flip):
    card, trump = map(parse_card, (hand, flip))
    unseen = set(full_deck()) - {card, trump}
    threats = {c for c in unseen if (suit_of(c) == suit_of(card) and c > card)
               or (suit_of(c) == suit_of(trump) != suit_of(card))}
    wins = sum(threats.isdisjoint(deal) for deal in combinations(unseen, 3))
    assert lead_win_probability(card, trump) == wins / 19600


def test_discard_guarantees_bid_and_trumping_can_bust():
    for choice, score in [("2S", 11), ("AH", 0)]:
        rnd = replay(CASES[-2])
        rnd.play_card(parse_card(choice))
        while rnd.phase == Phase.PLAYING:
            rnd.play_card(rnd.legal_cards()[0])
        assert rnd.round_scores[0] == score
    rows = rollouts(replay(CASES[-2]), V2Agent(HeuristicPolicy()), 30, 19)
    assert rows["2♠"]["exact"] == 1
    assert rows["A♥"]["exact"] < 1


def test_frozen_model_finishes_match():
    pytest.importorskip("onnxruntime")
    agent = V2Agent(OnnxPolicy(ROOT.parent / "web/public/models/oh_hell_v2.onnx"))
    rows = tournament({"v2": agent}, agent, 2, 33)
    assert len(rows["v2"]["by_size"]) == 10


def test_policy_probabilities_match_legal_actions_and_choice():
    pytest.importorskip("onnxruntime")
    from evaluate import load

    agent = load("v2", {})
    for case in CASES:
        view = perspective(replay(case))
        legal = view.legal_bids() if view.phase == Phase.BIDDING else view.legal_cards()
        probs = agent.probabilities(view)
        assert set(probs) == set(legal)
        assert sum(probs.values()) == pytest.approx(1)
        assert max(probs, key=probs.get) == agent.choose(view, random.Random(7))


def test_agent_sees_same_deals_despite_different_rng_consumption():
    class Recorder:
        def __init__(self, draws):
            self.deals = []
            self.draws = draws

        def choose(self, view, rng):
            for _ in range(self.draws):
                rng.random()
            if view.phase == Phase.BIDDING:
                self.deals.append((view.trump_card, view.hands[view.current_player]))
                return 0
            return view.legal_cards()[0]

    a, b = Recorder(0), Recorder(10)
    tournament({"a": a, "b": b}, V2Agent(RandomPolicy()), 2, 1)
    assert a.deals == b.deals
    assert len(a.deals) == 20
