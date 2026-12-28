"""Run one additional architecture against frozen scorer-depth controls."""
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic

import train_scorer_depth as depth
from train_architecture import run


def panels(root, output, candidate, controls):
    models = []
    for label in (*controls, candidate):
        folder = root if label == candidate else depth.ROOT
        for seed in depth.ORDER:
            models.extend(["--model", f"{label}-{seed}", str(folder/label/str(seed)/"model_20000000.onnx")])
    for label in controls:
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(output/f"panel-vs-{label}"),
               "--start", "1320000"]
        for seed in depth.ORDER:
            suffix = Path(str(seed))/"model_20000000.onnx"
            cmd.extend(["--pair", str(root/candidate/suffix), str(depth.ROOT/label/suffix)])
        subprocess.run(cmd, check=True)
    subprocess.run([sys.executable, "review_panel_bank.py", "--out", str(output/"tactics"), *models],
                   check=True)


def run_followup(jobs, root, output, candidate, controls, title):
    if root.exists() or output.exists():
        raise FileExistsError("Choose fresh paths")
    from evaluate_panel import frozen
    for seed in depth.ORDER:
        depth.prior.verify(seed)
        for label in controls:
            for step in depth.STEPS:
                path = depth.ROOT/label/str(seed)/f"model_{step * 1_000_000}.onnx"
                frozen(str(path), depth.OUTPUT/f"{seed}.json", {})
    root.mkdir()
    (root/candidate).mkdir()
    output.mkdir()
    (root/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times = [], {}, {}
    for seed in depth.ORDER:
        name = f"{candidate}-{seed}"
        start = monotonic()
        codes[name] = run((name, jobs[name]))
        times[name] = monotonic() - start
        (root/"exit-codes.json").write_text(json.dumps(codes))
        (root/"wall-seconds.json").write_text(json.dumps(times))
        if codes[name]:
            raise SystemExit(f"Check training log for {name}")
        report = depth.prior.base.compare(seed, root=root/candidate, variant=candidate,
            references={label: depth.ROOT/label for label in controls},
            mid_seed=depth.prior.MID, final_seed=depth.prior.FINAL)
        report["training_seconds"] = {candidate: times[name]}
        with (output/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (output/"README.md").write_text(depth.prior.base.summary(rows, candidate, title))
    panels(root, output, candidate, controls)
