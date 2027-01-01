"""Compare the joint gradient norm cap with the saved 0.5 controls."""
import json
from pathlib import Path

from train_epochs import check_updates
from train_lr_start import plan, prior, run_study

ROOT = Path("checkpoints/v4-grad-cap")
OUTPUT = Path("results/v4-grad-cap")
CAPS = {"cap1": 1.0}


def check_cap(label, seed):
    folder = ROOT/label/str(seed)
    info = check_updates(folder, seed, 6, 512)
    for directory, expected in ((folder, CAPS[label]), (prior.folder("linear", seed), 0.5)):
        with (directory/"model.diagnostics.jsonl").open() as f:
            config = json.loads(f.readline())["config"]
        if config["max_grad_norm"] != expected or config["gae_lambda"] != 0.95:
            raise ValueError(f"Unexpected gradient cap or GAE lambda in {directory}")
    return dict(info, max_grad_norm=CAPS[label], gae_lambda=0.95)


if __name__ == "__main__":
    run_study(plan(ROOT, CAPS, "--max-grad-norm"), tuple(CAPS), ROOT, OUTPUT,
              check_cap, "cap-checks.json", "V4 gradient norm cap (linear = 0.5)",
              1_480_000, "Completed PPO gradient cap panels")
