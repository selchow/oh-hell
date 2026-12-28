"""Screen encoder width and depth on the frozen two-layer strategy recipe."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic

import train_strategy_depth as control
import train_v4 as base
from train_architecture import run, STEPS
from train_v4_screen import MID, FINAL

ROOT = Path("checkpoints/v4-encoder-screen")
OUTPUT = Path("results/v4-encoder-screen")
BASELINE = control.ROOT / control.LABEL
SHAPES = {"e48": (48, 1), "e48x2": (48, 2), "e32": (32, 1), "e32x2": (32, 2)}
SEEDS = (55, 56)


def plan():
    original = control.plan()
    if original != json.loads((control.ROOT/"plan.json").read_text()):
        raise ValueError("Strategy settings changed")
    jobs = {}
    for label, (width, depth) in SHAPES.items():
        for seed in SEEDS:
            args = original[f"{control.LABEL}-{seed}"].copy()
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args + ["--suit-width", str(width), "--suit-depth", str(depth)]
    return jobs


def verify():
    for seed in SEEDS:
        base.verify(seed)
        prior = json.loads((control.OUTPUT/f"{seed}.json").read_text())
        if (prior["midpoint_seed"], prior["match_seed"], prior["matches"]) != (MID, FINAL, 2000):
            raise ValueError("Changed evaluation settings")
        for step in STEPS:
            path = BASELINE/str(seed)/f"model_{step * 1_000_000}.onnx"
            if sha256(path.read_bytes()).hexdigest() != prior["sha256"][str(path)]:
                raise ValueError(f"Changed baseline {path}")


def panel(label):
    cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/label/"panel"),
           "--start", "1340000"]
    for seed in SEEDS:
        suffix = Path(str(seed))/"model_20000000.onnx"
        cmd.extend(["--pair", str(ROOT/label/suffix), str(BASELINE/suffix)])
    subprocess.run(cmd, check=True)


def tactics():
    cmd = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for label, folder in [("e64", BASELINE), *((name, ROOT/name) for name in SHAPES)]:
        for seed in SEEDS:
            cmd.extend(["--model", f"{label}-{seed}", str(folder/str(seed)/"model_20000000.onnx")])
    subprocess.run(cmd, check=True)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    verify()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, times = {}, {}
    for label in SHAPES:
        (ROOT/label).mkdir()
        output = OUTPUT/label
        output.mkdir()
        rows = []
        for seed in SEEDS:
            key = f"{label}-{seed}"
            start = monotonic()
            codes[key] = run((key, jobs[key]))
            times[key] = monotonic() - start
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            (ROOT/"wall-seconds.json").write_text(json.dumps(times))
            if codes[key]:
                raise SystemExit(f"Check training log for {key}")
            report = base.compare(seed, root=ROOT/label, variant=label, references={"e64": BASELINE},
                                  mid_seed=MID, final_seed=FINAL)
            report["training_seconds"] = {label: times[key]}
            with (output/f"{seed}.json").open("x") as out:
                json.dump(report, out, indent=2)
            rows.append(report)
            (output/"README.md").write_text(base.summary(rows, label, f"{label} versus e64 at 20M"))
        panel(label)
        print(f"Completed {label} panel", flush=True)
    tactics()
    print("Completed encoder screen", flush=True)


if __name__ == "__main__":
    main()
