"""Compare the four new seed pairs and the historical seed on common deals."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys


def compare(seed, root, output, matches, samples):
    agents = []
    if seed == 42:
        agents = ["v3a-20m", "checkpoints/entropy/entropy_20000000.onnx"]
    else:
        for variant in ("fixed", "annealed"):
            checkpoint = root / f"seed-{seed}-{variant}" / "model_20000000.zip"
            model = checkpoint.with_suffix(".onnx")
            subprocess.run([sys.executable, "export_onnx.py", "--checkpoint", checkpoint,
                            "--output", model], check=True)
            agents.append(str(model))
    for mode, options in (
        ("scenarios", ["--seed", "800000", "--samples", str(samples)]),
        ("tournament", ["--seed", "960000", "--matches", str(matches),
                        "--opponents", "heuristic", "v2", "v3a-20m"]),
    ):
        subprocess.run([sys.executable, "-u", "evaluate.py", mode, "--agents", *agents,
                        *options, "--output", output / f"{seed}-{mode}.json"], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("checkpoints/entropy-pairs"))
    parser.add_argument("--output", type=Path, default=Path("results/entropy-pairs"))
    parser.add_argument("--matches", type=int, default=1000)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44, 45, 46])
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    with ThreadPoolExecutor(max_workers=2) as pool:
        tasks = [pool.submit(compare, s, args.root, args.output, args.matches, args.samples)
                 for s in args.seeds]
        for task in tasks:
            task.result()
