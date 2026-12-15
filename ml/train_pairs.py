"""Bounded parallel training for paired fixed and annealed entropy experiments."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys


def commands(root, seeds, steps):
    """Pair each seed with both schedules, keeping snapshots and results separate."""
    for seed in seeds:
        for variant in ("fixed", "annealed"):
            name = f"seed-{seed}-{variant}"
            args = ["--include-voids", "--seed", str(seed), "--timesteps", str(steps),
                    "--milestones", str(steps), "--ent-coef", "0.005",
                    "--save-path", str(root / name / "model.zip")]
            if variant == "annealed":
                args.extend(["--initial-entropy", "0.02", "--entropy-decay-steps", str(steps // 2)])
            yield name, args


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory for this batch")
    parser.add_argument("--jobs", type=int, required=True, help="Maximum simultaneous trainers")
    parser.add_argument("--seeds", type=int, nargs="+", default=[43, 44, 45, 46])
    parser.add_argument("--steps", type=int, default=20_000_000)
    args = parser.parse_args()
    if args.jobs < 1 or args.steps < 8 or len(set(args.seeds)) != len(args.seeds):
        parser.error("Use positive concurrency, at least eight steps and unique seeds")
    root = args.output
    root.mkdir(parents=True, exist_ok=False)
    plan = dict(commands(root, args.seeds, args.steps))
    (root / "plan.json").write_text(json.dumps(plan, indent=2) + "\n")

    def run(name):
        folder = root / name
        folder.mkdir()
        print(f"Starting {name}", flush=True)
        with (folder / "train.log").open("x") as log:
            status = subprocess.run(
                [sys.executable, "-u", str(Path(__file__).with_name("train.py")), *plan[name]],
                stdout=log, stderr=subprocess.STDOUT,
            ).returncode
        print(f"{name} exited with code {status}", flush=True)
        return status

    # Each subprocess owns its PyTorch RNG, environment and opponent pool.
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        outcomes = dict(zip(plan, pool.map(run, plan)))
    (root / "exit-codes.json").write_text(json.dumps(outcomes, indent=2) + "\n")
    if any(outcomes.values()):
        raise SystemExit("Some runs failed. See exit-codes.json and the individual logs.")


if __name__ == "__main__":
    main()
