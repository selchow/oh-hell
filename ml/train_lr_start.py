"""Compare V4 initial learning rates using the same linear schedule from 10M."""
import json
from math import isclose
from pathlib import Path
from time import monotonic

import train_lr_tail as prior
from train_architecture import run

ROOT = Path("checkpoints/v4-lr-start")
OUTPUT = Path("results/v4-lr-start")
RATES = {"lower": 0.00020, "higher": 0.00045}
BUDGET = 20_000_000


def plan(root=ROOT, variants=RATES, flag="--lr-start"):
    jobs = {}
    for seed in prior.SEEDS:
        study = prior.control(seed)
        saved = json.loads((study.ROOT/"plan.json").read_text())
        if saved != study.plan():
            raise ValueError("Changed baseline settings")
        for label, value in variants.items():
            args = saved[f"e12-{seed}"].copy()
            if int(args[args.index("--timesteps")+1]) != BUDGET:
                raise ValueError("Unexpected training budget")
            args[args.index("--save-path")+1] = str(root/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args + [flag, str(value)]
    return jobs


def check_rates(label, seed):
    def trace(path):
        with (path/"model.diagnostics.jsonl").open() as f:
            return [json.loads(line) for line in f]

    baseline = trace(prior.folder("linear", seed))
    candidate = trace(ROOT/label/str(seed))
    if not baseline or baseline[-1]["step"] < BUDGET or len(candidate) != len(baseline):
        raise ValueError("Incomplete diagnostic trace")
    shared = 0
    for row, ref in zip(candidate, baseline):
        step = row["step"]
        if step != ref["step"]:
            raise ValueError("Mismatched sample steps")
        if step >= BUDGET/2:
            shared += 1
            if row["learning_rate"] != ref["learning_rate"]:
                raise ValueError(f"Second-half LR changed at {step}")
        else:
            expected = RATES[label] + (0.000165 - RATES[label]) * step / (BUDGET/2)
            if not isclose(row["learning_rate"], expected, rel_tol=1e-10):
                raise ValueError(f"Incorrect initial decay at {step}")
    return dict(samples=len(candidate), identical_second_half_rates=shared)


def run_study(jobs, labels, root, output, check, checks_file, title, panel_start, completion, *, seeds=prior.SEEDS):
    if root.exists() or output.exists():
        raise FileExistsError("Choose fresh paths")
    prior.verify()
    root.mkdir()
    output.mkdir()
    (root/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times, checks = [], {}, {}, {}
    for seed in seeds:
        for label in labels:
            (root/label).mkdir(exist_ok=True)
            key = f"{label}-{seed}"
            start = monotonic()
            codes[key] = run((key, jobs[key]))
            times[key] = monotonic() - start
            (root/"exit-codes.json").write_text(json.dumps(codes))
            (root/"wall-seconds.json").write_text(json.dumps(times))
            if codes[key]:
                raise SystemExit(f"Check training log for {key}")
            checks[key] = check(label, seed)
            (output/checks_file).write_text(json.dumps(checks, indent=2))
        report = prior.evaluate(seed, tuple(labels), root)
        report["training_seconds"] = {k: times[f"{k}-{seed}"] for k in labels}
        with (output/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (output/"README.md").write_text(prior.base.summary(rows, labels[0], title))
        print(f"Completed seed {seed}", flush=True)
    prior.panels(tuple(labels), root, output, start=panel_start, seeds=seeds)
    print(completion, flush=True)


if __name__ == "__main__":
    run_study(plan(), tuple(RATES), ROOT, OUTPUT, check_rates, "rate-checks.json",
              "V4 initial learning rates", 1_390_000, "Completed initial learning rate panels")
