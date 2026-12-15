"""Vary the last trump rank in the made-bid fixture. Run from ml/."""
from copy import deepcopy
import json
from pathlib import Path
from evaluate import load
from oh_hell import card_to_str, parse_card
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay, rollouts


def main():
    base = next(c for c in json.loads(Path("scenarios.json").read_text()) if "middle trump" in c["name"])
    hashes, agents = {}, {}
    for seed in range(42, 47):
        data = json.loads(Path(f"results/entropy-pairs/{seed}-scenarios.json").read_text())
        for name in data["scenarios"]:
            agent = load(name, hashes)
            assert hashes[name] == data["sha256"][name]
            agents[name] = agent
    follow = load("checkpoints/entropy/entropy_60000000.onnx", hashes)
    ranks = {}
    for rank in ("3","4","5","6","7","9","10","J","Q","K","A"):
        case = deepcopy(base)
        card = rank + "H"
        swap = {"7H": card, card: "7H"}
        case["hands"] = [[swap.get(c,c) for c in h] for h in case["hands"]]
        rnd = replay(case)
        view = perspective(rnd)
        weights = {name: agent.probabilities(view)[parse_card(card)] for name,agent in agents.items()}
        results = rollouts(rnd, follow, 2000, 981000)
        ranks[card] = dict(weights=weights, rollouts=results)
        print(card, " ".join(f"{v:.1%}" for v in weights.values()), {k:v["exact"] for k,v in results.items()},flush=True)
    with Path("results/entropy-pairs/rank-probe.json").open("x") as out:
        json.dump(dict(sha256=hashes, seed=981000, samples=2000, ranks=ranks), out, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
