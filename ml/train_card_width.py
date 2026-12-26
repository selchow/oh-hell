"""Change only the shared V4 card scoring layer from 128 to 256."""
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import train_v4 as base
from train_architecture import run

ROOT = Path("checkpoints/v4-card256")
OUTPUT = Path("results/v4-card256")
MID, FINAL = 1_200_000, 1_210_000
LABEL = "card256"


def plan():
    jobs = base.plan()
    for seed, args in jobs.items():
        args[args.index("--save-path")+1] = str(ROOT / seed / "model.zip")
        args.extend(["--card-width", "256"])
    return jobs


def verify(seed):
    base.verify(seed)
    prior = json.loads((base.OUTPUT/f"{seed}.json").read_text())
    for step in base.STEPS:
        path = base.ROOT/str(seed)/f"model_{step * 1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != prior["sha256"][str(path)]:
            raise ValueError(f"Changed V4 control {path}")


def main():
    if base.plan() != json.loads((base.ROOT/"plan.json").read_text()):
        raise ValueError("V4 training schedule changed")
    for seed in base.SEEDS:
        verify(seed)
    run_study(plan(), ROOT, OUTPUT, verify, MID, FINAL, LABEL, "V4 card scorer width at 20M")


def run_study(jobs, root, output, verify_controls, mid, final, label, title, references=None):
    if root.exists() or output.exists():
        raise FileExistsError("Choose new paths")
    root.mkdir()
    output.mkdir()
    (root/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes = [], {}
    for name, args in jobs.items():
        start = perf_counter()
        codes[name] = run((name, args))
        elapsed = perf_counter()-start
        (root/"exit-codes.json").write_text(json.dumps(codes))
        if codes[name]:
            raise SystemExit(f"Check training log for {name}")
        verify_controls(int(name))
        report = base.compare(int(name), root=root, mid_seed=mid, final_seed=final,
                              variant=label, references=references)
        report["training_seconds"] = elapsed
        with (output/f"{name}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (output/"README.md").write_text(base.summary(rows, label, title))
        print(f"Completed seed {name}", flush=True)


if __name__ == "__main__":
    main()
