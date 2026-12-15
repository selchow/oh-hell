"""Check sensitivity to the two low side cards in the made-bid 7H puzzle."""
import json
from pathlib import Path

from evaluate import load
from oh_hell import parse_card
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay, rollouts


def main():
    case = next(c for c in json.loads(Path("scenarios.json").read_text())
                if c["name"] == "Made bid with one middle trump left")
    hashes = {}
    models = {"v3a-20m": load("v3a-20m", hashes)}
    for step in (10, 15, 20, 30, 40, 50, 60):
        models[f"{step}M"] = load(f"checkpoints/entropy/entropy_{step * 1000000}.onnx", hashes)
    rows = []
    for club in range(2, 8):
        for spade in range(2, 8):
            if (club, spade) == (3, 5):
                continue  # exclude the original fixture
            # Swap ranks throughout the fixture to keep all four hands legal.
            swap = {"3C": f"{club}C", f"{club}C": "3C", "5S": f"{spade}S", f"{spade}S": "5S"}
            hands = [[swap.get(card, card) for card in hand] for hand in case["hands"]]
            rnd = replay(dict(case, hands=hands))
            view = perspective(rnd)
            weights = {k: m.probabilities(view)[parse_card("7H")] for k,m in models.items()}
            scores = rollouts(rnd, models["60M"], 250, 950000 + len(rows))
            rows.append(dict(hand=hands[0], trump_weights=weights,
                             exact_60m={k: v["exact"] for k,v in scores.items()}))
    print(json.dumps(dict(sha256=hashes, samples=250, first_seed=950000, rows=rows),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
