"""Audit old examples and nominate new tactical cases across modern self-play sources."""
import argparse
import json
from pathlib import Path
import random

from evaluate_panel import opponents, frozen, v48, original
from oh_hell.discovery import collect, compare, paired_p
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay


class Policy:
    """Only legal keys are needed by discovery.compare, including for averaged agents."""
    def __init__(self, agent):
        self.choose = agent.choose

    def probabilities(self, view):
        return dict.fromkeys(view.legal_cards(), None)


def classify(view, agents):
    return {name: agent.choose(view, random.Random(0)) for name, agent in agents.items()}


def audit(root):
    hashes = {}
    pool = opponents(hashes)
    players = {"original": frozen(original(55), "results/v4-narrow-four/55.json", hashes),
               "v48": frozen(v48(55), "results/v4-narrow-four/55.json", hashes),
               "averaged": pool["avg"]}
    old = Path("results/discovery60")
    cases = json.loads((old / "bank.json").read_text())["cases"]
    legacy = []
    for row in json.loads((old / "confirm.json").read_text()):
        if row["confirmed"]:
            view = perspective(replay(cases[row["id"]]))
            legacy.append(dict(id=row["id"], old=row["preferred"], alternative=row["challenger"],
                               choices=classify(view, players)))
    (root/"legacy.json").write_text(json.dumps(legacy, indent=2))
    data = []
    for i, (name, agent) in enumerate(players.items()):
        for case in collect(agent, 400, 1_320_000+i):
            case.update(source=name, id=len(data))
            data.append(case)
    (root/"cases.json").write_text(json.dumps(data))
    picks = []
    with (root/"screen.jsonl").open("x") as out:
        for case in data:
            choices = classify(perspective(replay(case)), players)
            source = case["source"]
            test = compare(case, Policy(players[source]), pool["plain"], 16, 1_330_000+case["id"])
            test.pop("weights")
            print(json.dumps(dict(**test, choices=choices)), file=out)
            if test["gain"]["mean"] > 0:
                picks.append((test["gain"]["mean"], case, choices, test["challenger"]))
    # Nominate from different games within each source before using independent validation deals.
    finalists = []
    for name in players:
        seen = set()
        for _, case, choices, move in sorted(picks, key=lambda p: -p[0]):
            if case["source"] != name or case["game"] in seen:
                continue
            seen.add(case["game"])
            finalists.append((case, choices, move))
            if len(seen) == 4:
                break
    results = []
    for case, choices, move in finalists:
        tests = {}
        for j, continuation in enumerate(("plain", "v48")):
            test = compare(case, Policy(players[case["source"]]), pool[continuation],
                           512, 1_340_000+case["id"]*2+j, challenger=move)
            test.pop("weights")
            test["adjusted_p"] = min(1., paired_p(test)*len(finalists)*2)
            tests[continuation] = test
        results.append(dict(id=case["id"], source=case["source"], choices=choices,
                            alternative=move, tests=tests,
                            confirmed=all(t["adjusted_p"] < .05 for t in tests.values())))
        print(case["id"], case["source"], results[-1]["confirmed"], flush=True)
    (root/"confirmed.json").write_text(json.dumps(results, indent=2))
    (root/"protocol.json").write_text(json.dumps(dict(sha256=hashes, sources=list(players),
        per_source=400, screen=16, validation=512, continuations=["plain", "v48"]), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir()
    audit(args.output)
