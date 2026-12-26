"""Extend the V4.4 and V4.5 comparison after the initial two seeds finish."""
import json
from pathlib import Path
from time import perf_counter, sleep

import train_v4_pool as pool
from train_architecture import run
from report_counts import interval

screen = pool.screen
base = screen.prior.base
ROOT = Path("checkpoints/v4-pooling-extra")
OUTPUT = Path("results/v4-pooling-four")
LOG = Path("results/v45pool.log")
EXTRA = (57, 58)


def plan():
    jobs = {}
    original = screen.prior.plan()
    for seed, order in zip(EXTRA, (("compact", "summax"), ("summax", "compact"))):
        for label in order:
            args = original[str(seed)].copy()
            args[args.index("--net-width")+1] = "256"
            args[args.index("--save-path")+1] = str(ROOT / label / str(seed) / "model.zip")
            if label == "summax":
                args.append("--suit-max")
            jobs[f"{label}-{seed}"] = args
    return jobs


def ready():
    if "Completed seed 56" not in LOG.read_text().splitlines():
        return False
    codes = json.loads((pool.ROOT / "exit-codes.json").read_text())
    if codes != {"55": 0, "56": 0}:
        raise RuntimeError("Check V4.5 exits")
    return True


def evaluate(seed):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    screen.controls.verify(seed)
    checks = {}
    for step in screen.STEPS:
        path = ROOT / "compact" / str(seed) / f"model_{step*1_000_000}.zip"
        _, checks[str(path)] = checked_model(path)
    report = base.compare(seed, root=ROOT / "summax", variant="summax",
                          references={"card256": screen.prior.ROOT, "compact": ROOT / "compact"},
                          mid_seed=screen.MID, final_seed=screen.FINAL)
    report["checks"].update(checks)
    return report


def summary(rows):
    text = base.summary(rows, "summax", "V4.4 and V4.5 at 20M")
    lines = ["## Matched point differences against V3-A", "",
             "| Seed | Compact minus V4.1 | Sum plus max minus compact |",
             "|---|---:|---:|"]
    width, pooling = [], []
    for row in rows:
        t = row["tournaments"]["v3a-20m"]
        a, b, c = (t[k]["score"]["mean"] for k in ("card256", "compact", "summax"))
        width.append(b-a)
        pooling.append(c-b)
        lines.append(f"| {row['training_seed']} | {b-a:+.2f} | {c-b:+.2f} |")
    if len(rows) == 4:
        lines.append(f"| Mean [95% interval] | {interval(width)} | {interval(pooling)} |")
    return text + "\n" + "\n".join(lines) + "\n"


def main():
    for directory, expected in ((pool.ROOT, pool.plan()), (screen.ROOT, screen.plan()),
                                (screen.prior.ROOT, screen.prior.plan())):
        if json.loads((directory/"plan.json").read_text()) != expected:
            raise ValueError(f"Training settings changed in {directory}")
    for seed in EXTRA:
        screen.controls.verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh study paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    for label in ("compact", "summax"):
        (ROOT / label).mkdir()
    jobs = plan()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    print("Controls verified. Waiting for V4.5 seed 56 evaluation.", flush=True)
    while not ready():
        sleep(30)
    rows, codes, times = [], {}, {}
    for seed in screen.SEEDS:
        report = json.loads((pool.OUTPUT / f"{seed}.json").read_text())
        if (report["training_seed"], report["match_seed"], report["matches"]) != (seed, screen.FINAL, 2000):
            raise ValueError("Unexpected initial evaluation settings")
        (OUTPUT / f"{seed}.json").write_text(json.dumps(report, indent=2))
        rows.append(report)
    for job, args in jobs.items():
        label, seed = job.split("-")
        start = perf_counter()
        codes[job] = run((job, args))
        times[job] = perf_counter()-start
        (ROOT / "exit-codes.json").write_text(json.dumps(codes))
        (ROOT / "wall-seconds.json").write_text(json.dumps(times))
        if codes[job]:
            raise SystemExit(f"Check training log for {job}")
        if all(f"{k}-{seed}" in codes for k in ("compact", "summax")):
            report = evaluate(int(seed))
            report["training_seconds"] = times[f"summax-{seed}"]
            report["compact_seconds"] = times[f"compact-{seed}"]
            with (OUTPUT / f"{seed}.json").open("x") as out:
                json.dump(report, out, indent=2)
            rows.append(report)
            (OUTPUT / "README.md").write_text(summary(rows))
            print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
