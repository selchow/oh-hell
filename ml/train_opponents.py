"""Train with batched opponents, matching the existing 32-environment models."""
from hashlib import sha256
import json
from pathlib import Path

import train_environments as control
from train_architecture import run_batch

ROOT = Path("checkpoints/batched")
OUTPUT = Path("results/batched")
SEEDS = control.SEEDS
STEPS = control.STEPS


def plan():
    baseline = control.plan()
    jobs = {}
    for seed in SEEDS:
        args = baseline[f"env32-{seed}"].copy()
        name = f"batched-{seed}"
        args[args.index("--save-path")+1] = str(ROOT / name / "model.zip")
        jobs[name] = args + ["--batch-opponents"]
    return jobs


def verify_control(seed):
    record = json.loads((control.OUTPUT / f"{seed}.json").read_text())
    if record["training_seed"] != seed:
        raise ValueError("Wrong control report")
    folder = control.ROOT / f"env32-{seed}"
    for s in STEPS:
        path = folder / f"model_{s*1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
            raise ValueError(f"Changed control {path}")
    return folder


if __name__ == "__main__":
    if control.plan() != json.loads((control.ROOT/"plan.json").read_text()):
        raise ValueError("Control settings changed")
    for seed in SEEDS:
        verify_control(seed)
    run_batch(ROOT, OUTPUT, plan())
