"""V3-B end-of-run comparison. Run from ml/ after train_counts.py."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import subprocess
import sys

from compare_bank import compare_choices
from evaluate import load
from oh_hell import card_to_str, parse_card
from oh_hell.evaluation import OnnxAgent, perspective, tournament
from oh_hell.scenarios import evaluate, replay, rollouts
from train_counts import ROOT, SEEDS, STEPS

OUTPUT = Path("results/v3b")
BANK = Path("results/discovery60")
MATCH_SEED = 990000
MATCHES = 1000


def diagnostics(agent, cases):
    fixture = cases[-1]
    rank_weights = {}
    for rank in ("3","4","5","6","7","9","10","J","Q","K","A"):
        card = rank + "H"
        swap = {"7H": card, card: "7H"}
        hands = [[swap.get(c,c) for c in h] for h in fixture["hands"]]
        view = perspective(replay(dict(fixture, hands=hands)))
        rank_weights[card] = agent.probabilities(view)[parse_card(card)]
    bank = json.loads((BANK / "bank.json").read_text())["cases"]
    finals = json.loads((BANK / "confirm.json").read_text())
    moves = {}
    for row in finals:
        view = perspective(replay(bank[row["id"]]))
        move = agent.choose(view, random.Random(0))
        moves[row["id"]] = dict(card=card_to_str(move), nominated=move == row["challenger"],
                                make_rate=row["exact"][str(move)])
    return dict(ranks=rank_weights, finalists=moves)


def study(seed, baseline, candidate, matches, samples):
    hashes = {}
    control = load(str(baseline), hashes)
    model = load(str(candidate), hashes)
    agents = dict(control=control, counts=model, masked=OnnxAgent(model.policy, hide_counts=True))
    cases = json.loads(Path("scenarios.json").read_text())
    report = dict(training_seed=seed, match_seed=MATCH_SEED, matches=matches,
                  control=str(baseline), candidate=str(candidate), sha256=hashes,
                  scenarios=evaluate(agents, cases, 800000),
                  probes={key: diagnostics(a, cases) for key,a in agents.items()},
                  rollouts={}, samples=samples, rollout_seed=800000, tournaments={})
    for case in cases:
        if case.get("simulate"):
            report["rollouts"][case["name"]] = rollouts(replay(case), model, samples, 800000)
    for name in ("heuristic", "v2", "v3a-20m"):
        table = tournament(agents, load(name, hashes), matches, MATCH_SEED)
        report["tournaments"][name] = table
        print(seed, name, {k:r["score"]["mean"] for k,r in table.items()}, flush=True)
    report["bank"] = {}
    for key,path in (("control",baseline), ("counts",candidate)):
        data = compare_choices(BANK, str(path))
        del data["differences"]
        report["bank"][key] = data
    return report


def run(seed):
    base = Path(f"checkpoints/entropy-pairs/seed-{seed}-annealed/model_20000000.onnx")
    previous = json.loads(Path(f"results/entropy-pairs/{seed}-tournament.json").read_text())
    hashes = {}
    load(str(base), hashes)
    if hashes[str(base)] != previous["sha256"][str(base)]:
        raise ValueError("Matched control changed")
    cases = json.loads(Path("scenarios.json").read_text())
    milestones = {}
    for step in STEPS:
        path = ROOT / str(seed) / f"model_{step * 1_000_000}.zip"
        model = path.with_suffix(".onnx")
        subprocess.run([sys.executable, "export_onnx.py", "--checkpoint", path,
                        "--output", model], check=True)
        agent = load(str(model), hashes)
        milestones[step] = evaluate({"counts": agent}, cases, 800000)["counts"]
    report = study(seed, base, model, MATCHES, 2000)
    report["milestones"] = milestones
    report["sha256"].update(hashes)
    with (OUTPUT / f"{seed}.json").open("x") as out:
        json.dump(report, out, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    OUTPUT.mkdir()
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, SEEDS))
