"""Four concurrent trainers, original V3-A comparison or fresh depth sweep. Run from ml/."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from train_pairs import commands

ROOT = Path("checkpoints/architecture")
OUTPUT = Path("results/architecture")
SEEDS = (43, 44, 45, 46)
SHAPES = {"deep": (3, 384), "wide": (2, 512)}
STEPS = (2, 5, 10, 15, 20)
PAIRS = Path("checkpoints/entropy-pairs")


def control(seed):
    path = PAIRS / f"seed-{seed}-annealed/model_20000000.onnx"
    record = json.loads(Path(f"results/entropy-pairs/{seed}-tournament.json").read_text())
    if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
        raise ValueError(f"Control changed for seed {seed}")
    return path


DEPTH_ROOT = Path("checkpoints/depth")
DEPTH_OUTPUT = Path("results/depth")
DEPTH_SEEDS = (47, 48, 49, 50)
DEPTH_SHAPES = {f"d{d}": (d, 384) for d in range(2, 6)}


def plan(depth_study=False):
    root, seeds, shapes = ((DEPTH_ROOT, DEPTH_SEEDS, DEPTH_SHAPES) if depth_study
                           else (ROOT, SEEDS, SHAPES))
    configs = dict(commands(root, seeds, 20_000_000))
    if not depth_study:
        verify_controls()
    jobs = {}
    for seed in seeds:
        key = f"seed-{seed}-annealed"
        for label, (depth, width) in shapes.items():
            name = f"{label}-{seed}"
            args = configs[key].copy()
            args[args.index("--save-path")+1] = str(root / name / "model.zip")
            i = args.index("--milestones")+1
            args[i:i+1] = [str(s*1_000_000) for s in STEPS]
            jobs[name] = args + ["--net-depth", str(depth), "--net-width", str(width)]
    return jobs


def verify_controls():
    original = json.loads((PAIRS / "plan.json").read_text())
    configs = dict(commands(PAIRS, SEEDS, 20_000_000))
    for seed in SEEDS:
        control(seed)
        key = f"seed-{seed}-annealed"
        if configs[key] != original[key]:
            raise ValueError(f"Control settings changed for {seed}")


def run(item):
    name, args = item
    folder = Path(args[args.index("--save-path")+1]).parent
    folder.mkdir()
    print(f"Starting {name}", flush=True)
    with (folder / "train.log").open("x") as log:
        code = subprocess.run([sys.executable, "-u", "train.py", *args],
                              stdout=log, stderr=subprocess.STDOUT).returncode
    print(f"{name} exit {code}", flush=True)
    return code


def run_batch(root, output, jobs):
    if output.exists():
        sys.exit("Results already exist")
    root.mkdir()
    (root / "plan.json").write_text(json.dumps(jobs, indent=2))
    with ThreadPoolExecutor(max_workers=4) as pool:
        codes = dict(zip(jobs, pool.map(run, jobs.items())))
    (root / "exit-codes.json").write_text(json.dumps(codes))
    if any(codes.values()):
        sys.exit("Check individual training logs")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth-study", action="store_true")
    depth = parser.parse_args().depth_study
    root, output = (DEPTH_ROOT, DEPTH_OUTPUT) if depth else (ROOT, OUTPUT)
    jobs = plan(depth)
    run_batch(root, output, jobs)
