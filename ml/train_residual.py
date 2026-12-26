"""Matched residual study against saved depth controls. Run from ml/."""
import hashlib
import json
from pathlib import Path

from train_architecture import DEPTH_ROOT, DEPTH_OUTPUT, DEPTH_SEEDS, STEPS, plan, run_batch

ROOT = Path("checkpoints/residual")
OUTPUT = Path("results/residual")
DEPTHS = (3, 4, 5)


def model_path(root, depth, seed, step):
    return root / f"d{depth}-{seed}" / f"model_{step * 1_000_000}.onnx"


def check_controls(seed):
    record = json.loads((DEPTH_OUTPUT / f"{seed}.json").read_text())
    if record["training_seed"] != seed:
        raise ValueError("Wrong control seed")
    for depth in DEPTHS:
        for step in STEPS:
            path = model_path(DEPTH_ROOT, depth, seed, step)
            if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
                raise ValueError(f"Control mismatch at {path}")
    return record


def residual_plan():
    jobs = {}
    controls = plan(depth_study=True)
    # Schedule the longest jobs first to reduce the tail of the batch.
    for depth in reversed(DEPTHS):
        for seed in DEPTH_SEEDS:
            name = f"d{depth}-{seed}"
            args = controls[name].copy()
            args[args.index("--save-path")+1] = str(ROOT / name / "model.zip")
            jobs[name] = args + ["--residual"]
    return jobs


if __name__ == "__main__":
    if plan(True) != json.loads((DEPTH_ROOT / "plan.json").read_text()):
        raise ValueError("Depth training settings changed")
    for seed in DEPTH_SEEDS:
        check_controls(seed)
    run_batch(ROOT, OUTPUT, residual_plan())
