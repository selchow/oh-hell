"""V3-B matched to annealed V3-A seeds 43–46. Run from ml/."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path("checkpoints/v3b")
SEEDS = (43, 44, 45, 46)
STEPS = (2, 5, 10, 15, 20)


def command(seed):
    return ["--include-counts", "--seed", str(seed), "--timesteps", "20000000",
            "--initial-entropy", "0.02", "--entropy-decay-steps", "10000000",
            "--ent-coef", "0.005", "--net-width", "384",
            "--milestones", *(str(n * 1_000_000) for n in STEPS),
            "--save-path", str(ROOT / str(seed) / "model.zip")]


def run(seed):
    folder = ROOT / str(seed)
    folder.mkdir()
    with (folder / "train.log").open("x") as out:
        code = subprocess.run([sys.executable, "-u", "train.py", *command(seed)],
                              stdout=out, stderr=subprocess.STDOUT).returncode
    print(seed, "exit", code, flush=True)
    return code


if __name__ == "__main__":
    ROOT.mkdir()
    (ROOT / "plan.json").write_text(json.dumps({s: command(s) for s in SEEDS}, indent=2))
    with ThreadPoolExecutor(max_workers=4) as pool:
        codes = dict(zip(SEEDS, pool.map(run, SEEDS)))
    (ROOT / "exit-codes.json").write_text(json.dumps(codes))
    if any(codes.values()):
        sys.exit("Training failed, see per-seed logs")
