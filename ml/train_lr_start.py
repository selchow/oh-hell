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


def plan():
    jobs = {}
    for seed in prior.SEEDS:
        study = prior.control(seed)
        saved = json.loads((study.ROOT/"plan.json").read_text())
        if saved != study.plan():
            raise ValueError("Changed baseline settings")
        for label, rate in RATES.items():
            args = saved[f"e12-{seed}"].copy()
            if int(args[args.index("--timesteps")+1]) != BUDGET:
                raise ValueError("Unexpected training budget")
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args + ["--lr-start", str(rate)]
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


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    prior.verify()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times, checks = [], {}, {}, {}
    for seed in prior.SEEDS:
        for label in RATES:
            (ROOT/label).mkdir(exist_ok=True)
            key = f"{label}-{seed}"
            start = monotonic()
            codes[key] = run((key, jobs[key]))
            times[key] = monotonic() - start
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            (ROOT/"wall-seconds.json").write_text(json.dumps(times))
            if codes[key]:
                raise SystemExit(f"Check training log for {key}")
            checks[key] = check_rates(label, seed)
            (OUTPUT/"rate-checks.json").write_text(json.dumps(checks, indent=2))
        report = prior.evaluate(seed, tuple(RATES), ROOT)
        report["training_seconds"] = {k: times[f"{k}-{seed}"] for k in RATES}
        with (OUTPUT/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT/"README.md").write_text(prior.base.summary(rows, "lower", "V4 initial learning rates"))
        print(f"Completed seed {seed}", flush=True)
    prior.panels(tuple(RATES), ROOT, OUTPUT, start=1_390_000)
    print("Completed initial learning rate panels", flush=True)


if __name__ == "__main__":
    main()
