"""One fresh entropy experiment and paired checkpoint evaluations. Run from ml/."""
from pathlib import Path
import subprocess
import sys

CHECKPOINTS = Path("checkpoints/entropy")
RESULTS = Path("results/entropy")
STEPS = (2, 5, 10, 15, 20, 30, 40, 50, 60)
PYTHON = sys.executable


def evaluate(step):
    name = f"{step}M"
    checkpoint = CHECKPOINTS / f"entropy_{step * 1_000_000}.zip"
    model = checkpoint.with_suffix(".onnx")
    subprocess.run([PYTHON, "export_onnx.py", "--checkpoint", checkpoint,
                    "--output", model], check=True)
    subprocess.run([PYTHON, "evaluate.py", "scenarios", "--agents", model,
                    "--samples", "2000", "--seed", "800000",
                    "--output", RESULTS / f"{name}-puzzles.json"], check=True)
    agents = ["v3a-20m", model]
    if step > 20:
        agents.append(CHECKPOINTS / "entropy_20000000.onnx")
    subprocess.run([PYTHON, "evaluate.py", "tournament", "--agents", *agents,
                    "--opponents", "heuristic", "v2", "v3a-20m", "--seed", "940000",
                    "--matches", "1000", "--output", RESULTS / f"{name}.json"], check=True)


def main():
    CHECKPOINTS.mkdir()
    RESULTS.mkdir()
    args = [PYTHON, "-u", "train.py", "--include-voids", "--seed", "42",
            "--timesteps", "60000000", "--lr-decay-steps", "20000000",
            "--initial-entropy", "0.02", "--entropy-decay-steps", "10000000",
            "--ent-coef", "0.005", "--save-path", CHECKPOINTS / "entropy.zip",
            "--milestones", *(str(n * 1_000_000) for n in STEPS)]
    failed = []
    with (RESULTS / "train.log").open("x") as log, subprocess.Popen(
            args, stdout=subprocess.PIPE, text=True) as child:
        for line in child.stdout:
            log.write(line)
            log.flush()
            if line.startswith("Saved milestone "):
                n = int(line.split()[2]) // 1_000_000
                print("Evaluating", n, flush=True)
                try:
                    evaluate(n)
                except subprocess.CalledProcessError as exc:
                    failed.append(n)
                    print(exc, flush=True)
        if child.wait():
            raise SystemExit(f"Trainer failed with status {child.returncode}")
    if failed:
        raise SystemExit(f"Evaluation failures at {failed}")
    print("Training and evaluations complete", flush=True)


if __name__ == "__main__":
    main()
