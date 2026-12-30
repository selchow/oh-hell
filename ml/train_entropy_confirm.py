"""Independent confirmation of late entropy taper, paired with fresh controls."""
import json
from pathlib import Path
from statistics import mean
import subprocess
import sys

import evaluate_environments as evaluation
from evaluate_panel import TABLES
from report_metrics import outcome_table
from report_panel import paired
from train_architecture import run
import train_entropy_taper as first

ROOT = Path("checkpoints/v4-entropy-confirm")
OUTPUT = Path("results/v4-entropy-confirm")
SEEDS = (71, 72, 73, 74)
LABELS = ("hold", "taper")
START, DEALS = 1_440_000, 1920


def plan():
    saved = json.loads((first.ROOT/"plan.json").read_text())
    if saved != first.plan(first.ROOT, first.VARIANTS, "--final-entropy"):
        raise ValueError("Unexpected original settings")
    jobs = {}
    for seed in SEEDS:
        for label in LABELS:
            key = f"{label}-{seed}"
            args = saved["taper-55"].copy()
            args[args.index("--seed")+1] = str(seed)
            args[args.index("--save-path")+1] = str(ROOT/key/"model.zip")
            if label == "hold":
                index = args.index("--final-entropy")
                del args[index:index+2]
            jobs[key] = args
    return jobs


def primary(panel, seeds=SEEDS, start=START, count=DEALS):
    # Average lineups and model pairs within deal before estimating uncertainty.
    groups = {s: [] for s in range(start, start+count)}
    by_seed = {}
    expected = {(table, s) for table in TABLES for s in groups}
    for i, seed in enumerate(seeds):
        rows = {}
        with (panel/f"{i}.jsonl").open() as f:
            for row in map(json.loads, f):
                if row["panel"] == "Direct":
                    continue
                key = row["panel"], row["seed"]
                if key in rows:
                    raise ValueError("Duplicate panel record")
                rows[key] = row
        if rows.keys() != expected:
            raise ValueError("Incomplete external lineups")
        for (_, s), row in rows.items():
            groups[s].append(row)
        by_seed[seed] = mean(r["A"]["points"]-r["B"]["points"] for r in rows.values())
    return dict(taper_minus_hold_points=by_seed,
                by_deal=paired(groups.values(), ("points", "win", "exact")))


def panels():
    panel = OUTPUT/"panel"
    cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(panel),
           "--start", str(START), "--deals", str(DEALS)]
    tactics = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for seed in SEEDS:
        cmd.append("--pair")
        for label in ("taper", "hold"):
            key = f"{label}-{seed}"
            path = str(ROOT/key/"model_20000000.onnx")
            cmd.append(path)
            tactics.extend(["--model", key, path])
    subprocess.run(cmd, check=True)
    (OUTPUT/"primary.json").write_text(json.dumps(primary(panel), indent=2))
    subprocess.run(tactics, check=True)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    first.prior.verify()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, checks, reports = {}, {}, []
    for seed in SEEDS:
        for label in LABELS:
            key = f"{label}-{seed}"
            codes[key] = run((key, jobs[key]))
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            if codes[key]:
                raise SystemExit(f"Check training log for {key}")
        checks[seed] = first.check_pair(seed, ROOT/f"taper-{seed}", ROOT/f"hold-{seed}")
        (OUTPUT/"pair-checks.json").write_text(json.dumps(checks, indent=2))
        evaluation.run(seed, root=ROOT, output=OUTPUT, labels=LABELS,
                       mid_seed=1_420_000, final_seed=1_430_000)
        reports.append(json.loads((OUTPUT/f"{seed}.json").read_text()))
        lines = ["# V4 entropy confirmation", "",
                 " · ".join(f"[Seed {s}]({s}.json)" for s in checks)]
        (OUTPUT/"README.md").write_text("\n".join(lines + outcome_table(reports))+"\n")
        print(f"Completed seed {seed}", flush=True)
    panels()
    print("Completed entropy confirmation panel", flush=True)


if __name__ == "__main__":
    main()
