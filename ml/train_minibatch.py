"""V4 PPO minibatch sizes at six epochs and 8,192 transitions per rollout."""
from pathlib import Path

from train_epochs import check_updates
from train_lr_start import plan, run_study

ROOT = Path("checkpoints/v4-minibatch")
OUTPUT = Path("results/v4-minibatch")
SIZES = {"batch256": 256, "batch1024": 1024}


def check_batch(label, seed):
    return check_updates(ROOT/label/str(seed), seed, 6, SIZES[label])


if __name__ == "__main__":
    run_study(plan(ROOT, SIZES, "--batch-size"), tuple(SIZES), ROOT, OUTPUT,
              check_batch, "batch-checks.json", "V4 PPO minibatches (linear = 512)",
              1_450_000, "Completed PPO minibatch panels")
