"""Compare greedy moves before and after swapping canonical non-trump suits 1 and 2."""
from collections import Counter
import json
from pathlib import Path
import sys

from evaluate import load
from oh_hell import card_to_str, parse_card, suit_of
from oh_hell.encoding import card_to_canon, canon_to_card
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay


def swap(card, trump):
    slot, rank = divmod(card_to_canon(card, trump), 13)
    return canon_to_card(13 * (0, 2, 1, 3)[slot] + rank, trump)


def renamed(case):
    trump = suit_of(parse_card(case["trump"]))

    def cards(seq):
        return [card_to_str(swap(parse_card(c), trump), unicode_suit=False) for c in seq]

    return dict(case, hands=[cards(h) for h in case["hands"]], plays=cards(case["plays"]))


def main(output):
    cases = json.loads(Path("results/discovery60/bank.json").read_text())["cases"]
    hashes, agents = {}, {}
    for seed in range(55, 59):
        for label, folder in [("base", f"multicore/workers4-{seed}"), ("history", f"history-restart1/{seed}")]:
            agents[f"{label}-{seed}"] = load(f"checkpoints/{folder}/model_20000000.onnx", hashes)
    counts = {key: Counter() for key in agents}
    same_suit_positions = 0
    for case in cases:
        a, b = [perspective(replay(c)) for c in (case, renamed(case))]
        assert a.current_player == b.current_player and a.tricks_won == b.tricks_won
        assert len(a.legal_cards()) >= 2
        assert {swap(c, a.trump_suit) for c in a.legal_cards()} == set(b.legal_cards())
        same_suit = len({suit_of(c) for c in a.legal_cards()}) == 1
        same_suit_positions += same_suit
        for key, agent in agents.items():
            p = agent.probabilities(a)
            q = {swap(c, a.trump_suit): v for c, v in agent.probabilities(b).items()}
            assert p.keys() == q.keys()
            x, y = max(p, key=p.get), max(q, key=q.get)
            if x != y:
                counts[key]["changed"] += 1
                if same_suit:
                    counts[key]["same_suit_changed"] += 1
                if min(p[x], q[y]) >= .8:
                    counts[key]["both_at_least_80pct"] += 1
    print(same_suit_positions, counts)
    with Path(output).open("x") as f:
        json.dump(dict(positions=len(cases), same_suit_positions=same_suit_positions, counts=counts, sha256=hashes), f, indent=2)


if __name__ == "__main__":
    main(sys.argv[1])
