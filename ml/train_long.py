"""Matched plain three vs residual five, preserving the original first 20M."""
from pathlib import Path

from train_architecture import run_batch

ROOT = Path("checkpoints/long60")
OUTPUT = Path("results/long60")
SEEDS = (51, 52)
STEPS = (2, 5, 10, 15, 20, 30, 40, 50, 60)
NETS = {"plain3": 3, "residual5": 5}


def plan():
    jobs = {}
    for seed in SEEDS:
        for label, depth in NETS.items():
            name = f"{label}-{seed}"
            args = ["--include-voids", "--seed", str(seed), "--timesteps", "60000000",
                    "--milestones", *(str(s * 1_000_000) for s in STEPS),
                    "--ent-coef", "0.005", "--initial-entropy", "0.02",
                    "--entropy-decay-steps", "10000000", "--lr-decay-steps", "20000000",
                    "--net-depth", str(depth), "--net-width", "384",
                    "--save-path", str(ROOT / name / "model.zip")]
            if label == "residual5":
                args.append("--residual")
            jobs[name] = args
    return jobs


if __name__ == "__main__":
    run_batch(ROOT, OUTPUT, plan())
