"""V4.5 adds per-feature side-suit maxima to V4.4."""
from hashlib import sha256
import json
from pathlib import Path

import train_v4_screen as screen

ROOT = Path("checkpoints/v4-summax")
OUTPUT = Path("results/v4-summax")
COMPACT = screen.ROOT / "compact"


def plan():
    original = screen.plan()
    jobs = {}
    for seed in screen.SEEDS:
        args = original[f"compact-{seed}"].copy()
        args[args.index("--save-path")+1] = str(ROOT / str(seed) / "model.zip")
        jobs[str(seed)] = args + ["--suit-max"]
    return jobs


def verify(seed):
    screen.controls.verify(seed)
    record = json.loads((screen.OUTPUT / f"{seed}.json").read_text())
    for step in screen.STEPS:
        path = COMPACT / str(seed) / f"model_{step * 1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
            raise ValueError(f"Changed V4.4 control {path}")


if __name__ == "__main__":
    if screen.plan() != json.loads((screen.ROOT / "plan.json").read_text()):
        raise ValueError("V4.4 training settings changed")
    for seed in screen.SEEDS:
        verify(seed)
    screen.prior.run_study(plan(), ROOT, OUTPUT, verify, screen.MID, screen.FINAL,
                           "summax", "V4.5 sum plus maximum at 20M",
                           {"card256": screen.prior.ROOT, "compact": COMPACT})
