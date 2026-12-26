"""Alternating single-learner 20M runs, then paired evaluation. Run from ml/."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from time import perf_counter

from train_architecture import run
from train_environments import SEEDS, plan as reference

ROOT = Path("checkpoints/multicore")
OUTPUT = Path("results/multicore")
KEYS = ("serial", "workers4")


def plan():
    jobs = {}
    controls = reference()
    for i, seed in enumerate(SEEDS):
        for label in (KEYS if i % 2 == 0 else KEYS[::-1]):
            name = f"{label}-{seed}"
            args = controls[f"env32-{seed}"].copy()
            args[args.index("--save-path")+1] = str(ROOT / name / "model.zip")
            jobs[name] = args + ["--sim-workers", "0" if label == "serial" else "4"]
    return jobs


def evaluate_pair(seed):
    from evaluate_environments import run as compare
    compare(seed, root=ROOT, output=OUTPUT, labels=KEYS,
            mid_seed=1_110_000, final_seed=1_120_000)


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    ROOT.mkdir()
    jobs = plan()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    codes, wall = {}, {}
    for name, args in jobs.items():
        start = perf_counter()
        codes[name] = run((name, args))
        wall[name] = perf_counter() - start
        (ROOT / "wall-seconds.json").write_text(json.dumps(wall, indent=2))
        (ROOT / "exit-codes.json").write_text(json.dumps(codes, indent=2))
        if codes[name]:
            raise SystemExit(f"Check {name}/train.log")
    OUTPUT.mkdir()
    with ProcessPoolExecutor(max_workers=len(SEEDS)) as pool:
        list(pool.map(evaluate_pair, SEEDS))
    from evaluate_environments import summary
    reports = [json.loads((OUTPUT / f"{s}.json").read_text()) for s in SEEDS]
    report = summary(reports, keys=KEYS, labels=("serial", "four workers"),
                     title="Single-learner multicore simulation", load="one trainer at a time")
    a, b = [sum(wall[f"{k}-{s}"] for s in SEEDS) / len(SEEDS) for k in KEYS]
    report += (f"\nWhole training commands averaged {a/60:.2f} vs {b/60:.2f} minutes "
               f"({1-b/a:.1%} saved), including final updates and post-training checks.\n")
    (OUTPUT / "README.md").write_text(report)
    print(report, flush=True)


if __name__ == "__main__":
    main()
