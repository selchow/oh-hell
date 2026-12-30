"""V4 PPO epoch sweep against the saved six-epoch controls (linear in reports)."""
import json
from pathlib import Path

from train_lr_start import BUDGET, plan, prior, run_study

ROOT = Path("checkpoints/v4-epochs")
OUTPUT = Path("results/v4-epochs")
EPOCHS = {"epochs2": 2, "epochs4": 4, "epochs8": 8}


def trace(folder, epochs):
    with (folder/"model.diagnostics.jsonl").open() as f:
        rows = list(map(json.loads, f))
    if not rows or rows[-1]["step"] < BUDGET or rows[0]["config"]["n_epochs"] != epochs:
        raise ValueError(f"Incomplete or wrong training configuration in {folder}")
    if any(r["optimizer_steps"] != 16 * epochs for r in rows):
        raise ValueError(f"Unexpected update count in {folder}")
    return rows


def check_epochs(label, seed):
    baseline = trace(prior.folder("linear", seed), 6)
    rows = trace(ROOT/label/str(seed), EPOCHS[label])
    for row, ref in zip(rows, baseline, strict=True):
        for key in ("step", "learning_rate", "entropy_coefficient"):
            if row[key] != ref[key]:
                raise ValueError(f"{key} mismatch at {row['step']}")
    return dict(samples=len(rows), optimizer_steps_per_rollout=16 * EPOCHS[label],
                seconds=rows[-1]["seconds"], baseline_seconds=baseline[-1]["seconds"])


if __name__ == "__main__":
    run_study(plan(ROOT, EPOCHS, "--epochs"), tuple(EPOCHS), ROOT, OUTPUT,
              check_epochs, "epoch-checks.json", "V4 PPO epochs (linear = 6 epochs)",
              1_400_000, "Completed PPO epoch panels")
