"""Score another policy's choices using stored, paired continuation outcomes."""
import argparse
import json
from pathlib import Path
from statistics import mean

from evaluate import load
from oh_hell.evaluation import estimate, perspective
from oh_hell.scenarios import replay


def compare_choices(folder, name):
    protocol = json.loads((folder / "protocol.json").read_text())
    cases = json.loads((folder / "bank.json").read_text())["cases"]
    screen = json.loads((folder / "screen.json").read_text())
    hashes = {}
    other = load(name, hashes)
    if not hasattr(other, "probabilities"):
        raise ValueError("Use an ONNX model")
    games = {}
    changed = []
    for row in screen:
        case = cases[row["id"]]
        view = perspective(replay(case))
        weights = other.probabilities(view)
        choice = max(weights, key=weights.get)
        old = row["preferred"]
        bid = view.bids[view.current_player]
        gap = (row["exact"][str(choice)] - row["exact"][str(old)]) * (10 + bid)
        games.setdefault(case["game"], []).append(gap)
        if choice != old:
            changed.append(dict(id=row["id"], choice=choice, reference=old, points=gap))
    # Each game is one cluster. Exclude the last, potentially truncated match.
    values = [mean(v) for k,v in games.items() if k != max(games)]
    return dict(model=name, sha256=hashes, reference=protocol["model"],
                continuation=protocol["continuation"], positions=len(screen),
                full_matches=len(values), changed=len(changed),
                other_minus_reference_per_decision=estimate(values) if len(values)>1 else None,
                differences=sorted(changed, key=lambda row: row["points"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    report = compare_choices(args.folder, args.model)
    with args.output.open("x") as out:
        json.dump(report, out)
    print({k: v for k,v in report.items() if k != "differences"})
