"""Compare GAE lambda at fixed gamma, PPO settings and training budget."""
import json
from pathlib import Path

from train_epochs import check_updates
from train_lr_start import plan, prior, run_study

ROOT = Path("checkpoints/v4-gae")
OUTPUT = Path("results/v4-gae")
LAMBDAS = {"gae90": 0.90, "gae100": 1.0}


def check_gae(label, seed):
    folder = ROOT/label/str(seed)
    info = check_updates(folder, seed, 6, 512)
    for directory, expected in ((folder, LAMBDAS[label]), (prior.folder("linear", seed), 0.95)):
        with (directory/"model.diagnostics.jsonl").open() as f:
            config = json.loads(f.readline())["config"]
        if config["gae_lambda"] != expected or config["gamma"] != 1:
            raise ValueError(f"Unexpected GAE settings in {directory}")
    return dict(info, gae_lambda=LAMBDAS[label], gamma=1.0)


if __name__ == "__main__":
    run_study(plan(ROOT, LAMBDAS, "--gae-lambda"), tuple(LAMBDAS), ROOT, OUTPUT,
              check_gae, "gae-checks.json", "V4 PPO GAE lambda (linear = 0.95)",
              1_470_000, "Completed PPO GAE panels")
