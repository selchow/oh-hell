"""Confirm the 32-wide encoder and test narrower encoders on the same recipe."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic, sleep

import train_encoder_screen as screen
import train_strategy_confirm as strategy
from train_architecture import STEPS, run
from train_v4 import compare, summary, verify
from train_v4_screen import MID, FINAL

ROOT = Path("checkpoints/v4-encoder-confirm")
OUTPUT = Path("results/v4-encoder-confirm")
SHAPES = {"e32": (32, 1), "e24": (24, 1), "e16": (16, 1),
          "e24x2": (24, 2), "e16x2": (16, 2)}
NEW = (57, 58)
OLD = (55, 56)


def seeds(label):
    return NEW if label == "e32" else OLD


def plan():
    recipes = {}
    for study, expected in [(strategy, strategy.plan()), (screen.control, screen.control.plan())]:
        saved = json.loads((study.ROOT/"plan.json").read_text())
        if saved != expected:
            raise ValueError(f"Changed recipe in {study.ROOT}")
        recipes.update(saved)
    jobs = {}
    for label, (width, depth) in SHAPES.items():
        for seed in seeds(label):
            args = recipes[f"strategy2-{seed}"].copy()
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args + ["--suit-width", str(width), "--suit-depth", str(depth)]
    return jobs


def baseline(seed):
    if seed in NEW:
        return strategy.ROOT/"strategy2", strategy.OUTPUT/"strategy2"
    return screen.BASELINE, screen.control.OUTPUT


def check_controls():
    screen.verify()
    for seed in OLD + NEW:
        verify(seed)
        refs = [baseline(seed)]
        if seed in OLD:
            refs.append((screen.ROOT/"e32", screen.OUTPUT/"e32"))
        for folder, results in refs:
            report = json.loads((results/f"{seed}.json").read_text())
            if (report["training_seed"], report["match_seed"], report["midpoint_seed"]) != (seed, FINAL, MID):
                raise ValueError("Mismatched baseline")
            for step in STEPS:
                path = folder/str(seed)/f"model_{step*1_000_000}.onnx"
                if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                    raise ValueError(f"Changed control {path}")


def wait_for_screen():
    print("Waiting for encoder screen and tactics", flush=True)
    deadline = monotonic() + 3*3600
    while monotonic() < deadline:
        if "Completed encoder screen" in Path("results/encoderscreen.log").read_text().splitlines():
            codes = json.loads((screen.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(screen.plan(), 0):
                raise ValueError("Incomplete encoder screen")
            return
        sleep(60)
    raise TimeoutError("Check results/encoderscreen.err")


def model(label, seed):
    suffix = Path(str(seed))/"model_20000000.onnx"
    if label == "plain":
        return Path(f"checkpoints/multicore/workers4-{seed}")/suffix.name
    if label == "e64":
        return baseline(seed)[0]/suffix
    root = screen.ROOT if label == "e32" and seed in OLD else ROOT
    return root/label/suffix


def panel(label, ref, group):
    cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/label/f"panel-vs-{ref}"),
           "--start", "1350000", "--opponent-seed", "56" if ref == "e64" else "58"]
    for seed in group:
        cmd.extend(["--pair", str(model(label, seed)), str(model(ref, seed))])
    subprocess.run(cmd, check=True)


def tactics():
    cmd = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for label in ("e64", *SHAPES):
        for seed in (OLD + NEW if label in ("e64", "e32") else OLD):
            cmd.extend(["--model", f"{label}-{seed}", str(model(label, seed))])
    subprocess.run(cmd, check=True)


def run_group(root, results, label, group, refs, jobs, codes, times):
    (root/label).mkdir()
    output = results/label
    output.mkdir()
    rows = []
    for seed in group:
        key = f"{label}-{seed}"
        start = monotonic()
        codes[key] = run((key, jobs[key]))
        times[key] = monotonic() - start
        (root/"exit-codes.json").write_text(json.dumps(codes))
        (root/"wall-seconds.json").write_text(json.dumps(times))
        if codes[key]:
            raise SystemExit(f"Check {key} training log")
        report = compare(seed, root=root/label, variant=label, references=refs,
                         mid_seed=MID, final_seed=FINAL)
        report["training_seconds"] = {label: times[key]}
        with (output/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (output/"README.md").write_text(summary(rows, label, f"{label} encoder at 20M"))


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    check_controls()
    wait_for_screen()
    check_controls()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, times = {}, {}
    for label in SHAPES:
        group = seeds(label)
        refs = {"e64": baseline(group[0])[0]}
        if group == OLD:
            refs["e32"] = screen.ROOT/"e32"
        run_group(ROOT, OUTPUT, label, group, refs, jobs, codes, times)
        if label == "e32":
            panel(label, "e64", NEW)
            panel(label, "plain", OLD + NEW)
        else:
            panel(label, "e32", OLD)
            if label.endswith("x2"):
                panel(label, label.removesuffix("x2"), OLD)
        print(f"Completed {label} panels", flush=True)
    tactics()
    print("Completed encoder confirmation", flush=True)


if __name__ == "__main__":
    main()
