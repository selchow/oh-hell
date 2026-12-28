"""Matched-budget card scorers with a newly instrumented V4.8 control."""
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter

import train_v4_scorer as prior
from train_architecture import STEPS, run

ROOT = Path("checkpoints/v4-scorer-depth")
OUTPUT = Path("results/v4-scorer-depth")
WIDTH = {1: 256, 2: 140, 3: 112}
ORDER = {55: (1, 2, 3), 56: (3, 2, 1)}


def plan():
    jobs = {}
    original = prior.controls.narrow.plan(prior.BASELINE)
    for seed, depths in ORDER.items():
        for depth in depths:
            args = original[f"w96-{seed}"].copy()
            args[args.index("--card-width")+1] = str(WIDTH[depth])
            args[args.index("--save-path")+1] = str(ROOT / f"d{depth}" / str(seed) / "model.zip")
            jobs[f"d{depth}-{seed}"] = args + ["--card-depth", str(depth)]
    return jobs


def evaluate(seed):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    checks = {}
    for depth in (1, 2):
        for step in STEPS:
            path = ROOT / f"d{depth}" / str(seed) / f"model_{step * 1_000_000}.zip"
            _, checks[str(path)] = checked_model(path)
    report = prior.base.compare(seed, root=ROOT/"d3", variant="d3",
                                references={"d1": ROOT/"d1", "d2": ROOT/"d2"},
                                mid_seed=prior.MID, final_seed=prior.FINAL)
    report["checks"].update(checks)
    return report


def panels():
    from evaluate_panel import frozen
    models = []
    for depth in WIDTH:
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/f"panel-d{depth}"),
               "--start", "1320000"]
        for seed in ORDER:
            path = str(ROOT/f"d{depth}"/str(seed)/"model_20000000.onnx")
            frozen(path, OUTPUT/f"{seed}.json", {})
            models.extend(["--model", f"d{depth}-{seed}", path])
            cmd.extend(["--pair", path, str(ROOT/"d1"/str(seed)/"model_20000000.onnx")])
        if depth != 1:
            subprocess.run(cmd, check=True)
    subprocess.run([sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics"), *models],
                   check=True)


def main():
    for seed in ORDER:
        prior.verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times = [], {}, {}
    for seed, depths in ORDER.items():
        for depth in depths:
            (ROOT/f"d{depth}").mkdir(exist_ok=True)
            name = f"d{depth}-{seed}"
            start = perf_counter()
            codes[name] = run((name, jobs[name]))
            times[name] = perf_counter() - start
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            (ROOT/"wall-seconds.json").write_text(json.dumps(times))
            if codes[name]:
                raise SystemExit(f"Check training log for {name}")
        report = evaluate(seed)
        report["training_seconds"] = {f"d{d}": times[f"d{d}-{seed}"] for d in depths}
        with (OUTPUT/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT/"README.md").write_text(prior.base.summary(rows, "d3", "Card scorer depth at 20M"))
        print(f"Completed seed {seed}", flush=True)
    panels()
    print("Completed depth panels", flush=True)


if __name__ == "__main__":
    main()
