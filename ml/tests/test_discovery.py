import json
import random
from pathlib import Path

import pytest

from oh_hell import Phase, OhHellRound, parse_card, suit_of
from oh_hell.discovery import collect, compare, finish, paired_p, sampler
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay


class FirstLegal:
    def choose(self, view, rng):
        assert all(not h for i,h in enumerate(view.hands) if i != view.current_player)
        if view.phase == Phase.BIDDING:
            return 0
        return view.legal_cards()[0]

    def probabilities(self, view):
        return {c: float(i == 0) for i,c in enumerate(view.legal_cards())}


def test_samples_replay_and_branches_preserve_view():
    rng = random.Random(220)
    agent = FirstLegal()
    for case in collect(agent, 80, 905):
        view = perspective(replay(case))
        seat = view.current_player
        assert 2 <= len(view.hands[seat]) <= 4 and len(view.legal_cards()) > 1
        draw = sampler(view)
        for _ in range(3):
            hands = draw(rng)
            assert hands[seat] == view.hands[seat]
            initial = [h.copy() for h in hands]
            history = [p for t in view.completed_tricks for p in t.plays] + view.current_trick
            for p,c in history:
                initial[p].append(c)
            rnd = OhHellRound.from_deal(initial, view.trump_card, view.dealer)
            for b in case["bids"]:
                rnd.place_bid(b)
            for p,c in history:
                assert rnd.current_player == p
                rnd.play_card(c)
            assert rnd.hands == hands
            card = view.legal_cards()[-1]
            outcome = finish(view, hands, card, agent, rng)
            rnd.play_card(card)
            while rnd.phase == Phase.PLAYING:
                rnd.play_card(rnd.legal_cards()[0])
            assert outcome == int(rnd.round_scores[seat] > 0)


def test_only_trump_can_remain_after_unbroken_lead():
    rnd = replay(dict(hands=[["3H","4H","5H"],["2D","2C","2S"],
                             ["6H","7H","8H"],["9D","10D","JD"]],
                      dealer=3, trump="2H", bids=[1,1,1,1], plays=["3H"]))
    draw = sampler(perspective(rnd))
    for i in range(50):
        assert all(suit_of(c) == rnd.trump_suit for c in draw(random.Random(i))[0])


def test_hidden_cards_do_not_influence_comparison():
    case = dict(json.loads((Path(__file__).parents[1] / "scenarios.json").read_text())[-1], id=1)
    agent = FirstLegal()
    first = compare(case, agent, agent, 100, 12, parse_card("7H"))
    case["hands"][1][1], case["hands"][2][1] = case["hands"][2][1], case["hands"][1][1]
    assert compare(case, agent, agent, 100, 12, parse_card("7H")) == first


def test_exact_paired_tail():
    assert paired_p(dict(wins=0, losses=0)) == 1
    assert paired_p(dict(wins=9, losses=1)) == pytest.approx(11 / 1024)
