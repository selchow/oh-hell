"""Paired 8 vs 32 environment study. Run from ml/."""
from pathlib import Path

from train_architecture import STEPS, run_batch

ROOT = Path("checkpoints/env-count")
OUTPUT = Path("results/env-count")
SEEDS = (55, 56, 57, 58)
COUNTS = (8, 32)


def plan():
    jobs = {}
    for seed in SEEDS:
        for count in COUNTS:
            name = f"env{count}-{seed}"
            jobs[name] = [
                "--include-voids", "--seed", str(seed), "--n-envs", str(count),
                "--net-depth", "3", "--net-width", "384", "--timesteps", "20000000",
                "--initial-entropy", "0.02", "--entropy-decay-steps", "10000000",
                "--ent-coef", "0.005", "--milestones", *(str(s*1_000_000) for s in STEPS),
                "--save-path", str(ROOT / name / "model.zip"),
            ]
    return jobs


if __name__ == "__main__":
    run_batch(ROOT, OUTPUT, plan())
