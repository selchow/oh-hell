"""Paired V3-A architecture study. Run from ml/ after train_architecture.py."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from report_metrics import outcome_table
from statistics import mean
import subprocess
import sys

from compare_bank import compare_choices
from evaluate import load
from evaluate_counts import BANK, diagnostics
from oh_hell.evaluation import tournament
from oh_hell.scenarios import evaluate, replay, rollouts
from report_counts import interval
from train_architecture import ROOT, OUTPUT, SEEDS, SHAPES, STEPS, control

from train_architecture import DEPTH_ROOT, DEPTH_OUTPUT, DEPTH_SHAPES, DEPTH_SEEDS

DEPTH_MATCH_SEED = 1_020_000
MATCH_SEED = 1_010_000
OPPONENTS = ("v3a-20m", "v2", "heuristic")


def study(seed, paths, hashes, cases, matches=1000, samples=2000, match_seed=MATCH_SEED, *, tournament_only=None):
    agents = {key: load(str(path), hashes) for key, path in paths.items()}
    report = dict(training_seed=seed, match_seed=match_seed, matches=matches,
                  sha256=hashes, scenarios=evaluate(agents, cases, 800000),
                  probes={k: diagnostics(a, cases) for k, a in agents.items()},
                  samples=samples, rollout_seed=800000, rollouts={}, tournaments={}, bank={})
    lineup = {**agents, **(tournament_only or {})}
    for name in OPPONENTS:
        report["tournaments"][name] = tournament(lineup, load(name, hashes), matches, match_seed)
        print(f"{seed} finished {name}", flush=True)
    for key, agent in agents.items():
        report["rollouts"][key] = {
            c["name"]: rollouts(replay(c), agent, samples, 800000)
            for c in cases if c.get("simulate")
        }
        data = compare_choices(BANK, str(paths[key]))
        del data["differences"]
        report["bank"][key] = data
    return report


def run(seed, depth=False):
    root, output, shapes, match_seed = (
        (DEPTH_ROOT, DEPTH_OUTPUT, DEPTH_SHAPES, DEPTH_MATCH_SEED) if depth
        else (ROOT, OUTPUT, SHAPES, MATCH_SEED)
    )
    cases = json.loads(Path("scenarios.json").read_text())
    paths = {} if depth else {"control": control(seed)}
    milestones, hashes = {}, {}
    for key in shapes:
        milestones[key] = {}
        for step in STEPS:
            path = root / f"{key}-{seed}" / f"model_{step * 1_000_000}.zip"
            model = path.with_suffix(".onnx")
            if model.exists():
                raise FileExistsError(model)
            subprocess.run([sys.executable, "export_onnx.py", "--checkpoint", path,
                            "--output", model], check=True)
            agent = load(str(model), hashes)
            milestones[key][step] = evaluate({key: agent}, cases, 800000)[key]
        paths[key] = model
    report = study(seed, paths, hashes, cases, match_seed=match_seed)
    report["milestones"] = milestones
    with (output / f"{seed}.json").open("x") as out:
        json.dump(report, out, indent=2, ensure_ascii=False)
    return report


def summary(reports, depth=False):
    seeds = DEPTH_SEEDS if depth else SEEDS
    keys = list(DEPTH_SHAPES) if depth else ["control", *SHAPES]
    labels = ["2×384", "3×384", "4×384", "5×384"] if depth else ["2×384", "3×384", "2×512"]
    deltas = ["3−2", "4−2", "5−2"] if depth else ["Deep Δ", "Wide Δ"]
    lines = ["# V3-A architecture comparison", "",
             " · ".join(f"[Seed {s}]({s}.json)" for s in seeds), "",
             "Mean match points and paired differences from 2×384 at 20M. Approximate 95% intervals use four training seeds, conditional on the shared deals.", "",
             "| Opponent | " + " | ".join(labels + deltas) + " |",
             "|---|" + "---:|" * (len(labels) + len(deltas))]
    for opp in OPPONENTS:
        tables = [r["tournaments"][opp] for r in reports]
        scores = [f'{mean(t[k]["score"]["mean"] for t in tables):.2f}' for k in keys]
        gaps = [interval([t[k]["paired_points"]["mean"] for t in tables]) for k in keys[1:]]
        lines.append("| " + " | ".join([opp, *scores, *gaps]) + " |")
    lines += outcome_table(reports, dict(zip(keys, labels)))
    lines += ["", "## Middle trump / ace discard", "",
              "| Seed | Network | 2M | 5M | 10M | 15M | 20M |", "|---|---|---|---|---|---|---|"]
    for r in reports:
        for key in keys:
            history = r["milestones"].get(key, {20: r["scenarios"][key]})
            moves = [" / ".join(s["cases"][i]["choice"] for i in (-1, -2)) for s in history.values()]
            lines.append(f"| {r['training_seed']} | {key} | " + " | ".join(["—"]*(5-len(moves))+moves) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth-study", action="store_true")
    depth = parser.parse_args().depth_study
    seeds, output = (DEPTH_SEEDS, DEPTH_OUTPUT) if depth else (SEEDS, OUTPUT)
    output.mkdir()
    with ThreadPoolExecutor(max_workers=2) as pool:
        reports = list(pool.map(lambda seed: run(seed, depth), seeds))
    (output / "README.md").write_text(summary(reports, depth))
