import pytest
from itertools import permutations

from evaluate import load
from evaluate_panel import games, layout, record
from oh_hell.evaluation import play, play_table
from report_panel import paired


def test_balanced_seating():
    assert {tuple(layout(i)[1]) for i in range(24)} == set(permutations(range(4)))


def test_match_compatibility_and_margins():
    a, b = load("random", {}), load("heuristic", {})
    table = play_table([b,b,a,b], 7)
    assert table[2] == play(a,b,7,2)
    assert sum(r.win for r in table) == pytest.approx(1)
    assert sum(record(table,i)["margin"] for i in range(4)) == pytest.approx(0)
    assert all(len(r.rounds)==10 for r in table)
    with pytest.raises(ValueError):
        play_table([a,b], 7)


def test_direct_swap_and_identical_controls():
    a, b = load("random", {}), load("heuristic", {})
    agents = dict(A=a, B=b, avg=a, v48=b, heuristic=b)
    direct = games(agents, 8, 42, "Direct")
    swapped = games(dict(agents, A=b, B=a), 8, 42, "Direct")
    assert direct["A"] == swapped["B"]
    assert direct["B"] == swapped["A"]
    for panel in ("Mixed","Direct"):
        pair = games(dict(agents,B=a), 3, 42, panel)
        assert pair["A"] == pair["B"]


def test_average_seed_pairs_before_estimating_deal_variance():
    def row(x):
        return {"A":{"win":x}, "B":{"win":0}}
    stats = paired([[row(1),row(0)], [row(0),row(1)]], ["win"])
    assert stats["delta"]["win"]["ci95"] == [.5,.5]


def test_bid_coverage_includes_swaps_and_zeroes():
    from report_panel import bid_table
    from evaluate_panel import TABLES
    from oh_hell.evaluation import add_bids

    assert add_bids({}, [(3, 1, 1, 11), (3, 1, 0, 0)])["3"] == {
        "counts": [0, 2, 0, 0], "made": [0, 1, 0, 0]}
    assert bid_table([{}]) == []
    agent = load("heuristic", {})
    agents = dict.fromkeys(["A", "B", "avg", "v48", "heuristic", "plain", "v3a"], agent)
    meta = {"deals": 1, "bids": {}}
    for panel in [*TABLES, "Direct"]:
        bins = meta["bids"][panel] = {"A": {}, "B": {}}
        assert games(agents, 0, 42, panel, bins) == games(agents, 0, 42, panel)
        assert bins["A"] == bins["B"]
        assert sum(bins["A"]["10"]["counts"]) == (2 if panel == "Direct" else 1)
    assert any("| 0 | A | 10 |" in line for line in bid_table([meta]))
    assert any("never bid" in line for line in bid_table([meta]))
    meta["bids"]["Direct"]["B"]["10"]["counts"][0] += 1
    with pytest.raises(ValueError):
        bid_table([meta])
