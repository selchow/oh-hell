"""Confirm 96×2 on held-out seeds, then combine it with the 96×96 scorer."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic, sleep

import train_full_scorer as full
import train_strategy_depth as strategy
import train_compact_scorer as compact
import train_scorer_depth as depth
import train_v4_confirm as prior
from train_architecture import STEPS, run
from train_v4_screen import MID, FINAL

ROOT = Path("checkpoints/v4-strategy-confirm")
OUTPUT = Path("results/v4-strategy-confirm")
GROUPS = {"strategy2": (57, 58), "combined": (55, 56)}


def controls(label):
    if label == "strategy2":
        return {"d1": (prior.ROOT/"w96", prior.OUTPUT)}
    return {"d1": (depth.ROOT/"d1", depth.OUTPUT),
            "strategy2": (strategy.ROOT/strategy.LABEL, strategy.OUTPUT),
            "d2w96": (compact.ROOT/compact.LABEL, compact.OUTPUT)}


def plan():
    jobs = {}
    for label, seeds in GROUPS.items():
        source, directory, prefix = ((prior.plan(), prior.ROOT, "w96") if label == "strategy2"
                                     else (compact.plan(), compact.ROOT, compact.LABEL))
        saved = json.loads((directory/"plan.json").read_text())
        for seed in seeds:
            key = f"{prefix}-{seed}"
            if source[key] != saved[key]:
                raise ValueError(f"Changed training settings for {key}")
            args = source[key].copy()
            args[args.index("--net-depth")+1] = "2"
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args
    return jobs


def verify():
    for label, seeds in GROUPS.items():
        for seed in seeds:
            prior.verify(seed)
            for folder, results in controls(label).values():
                hashes = json.loads((results/f"{seed}.json").read_text())["sha256"]
                for step in STEPS:
                    path = folder/str(seed)/f"model_{step * 1_000_000}.onnx"
                    if sha256(path.read_bytes()).hexdigest() != hashes[str(path)]:
                        raise ValueError(f"Changed checkpoint {path}")


def wait_for_full():
    print("Waiting for full scorer panels", flush=True)
    deadline = monotonic() + 5*3600
    while monotonic() < deadline:
        if "Completed full scorer panels" in Path("results/scorerfull.log").read_text().splitlines():
            codes = json.loads((full.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(full.plan(), 0):
                raise ValueError("Incomplete full scorer training")
            return
        sleep(60)
    raise TimeoutError("Check results/scorerfull.log and .err")


def panels(label, output):
    seeds = GROUPS[label]
    opponent = 56 if 58 in seeds else 58
    models = []
    for name, folder in [(label, ROOT/label)] + [(k, v[0]) for k, v in controls(label).items()]:
        for seed in seeds:
            models.extend(["--model", f"{name}-{seed}", str(folder/str(seed)/"model_20000000.onnx")])
    for name, (folder, _) in controls(label).items():
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(output/f"panel-vs-{name}"),
               "--start", "1330000", "--opponent-seed", str(opponent)]
        for seed in seeds:
            suffix = Path(str(seed))/"model_20000000.onnx"
            cmd.extend(["--pair", str(ROOT/label/suffix), str(folder/suffix)])
        subprocess.run(cmd, check=True)
    subprocess.run([sys.executable, "review_panel_bank.py", "--out", str(output/"tactics"), *models],
                   check=True)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    verify()
    wait_for_full()
    verify()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, times = {}, {}
    for label, seeds in GROUPS.items():
        rows = []
        output = OUTPUT/label
        output.mkdir()
        (ROOT/label).mkdir()
        for seed in seeds:
            name = f"{label}-{seed}"
            start = monotonic()
            codes[name] = run((name, jobs[name]))
            times[name] = monotonic() - start
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            (ROOT/"wall-seconds.json").write_text(json.dumps(times))
            if codes[name]:
                raise SystemExit(f"Check training log for {name}")
            report = depth.prior.base.compare(seed, root=ROOT/label, variant=label,
                references={k: v[0] for k, v in controls(label).items()}, mid_seed=MID, final_seed=FINAL)
            report["training_seconds"] = {label: times[name]}
            with (output/f"{seed}.json").open("x") as out:
                json.dump(report, out, indent=2)
            rows.append(report)
            (output/"README.md").write_text(depth.prior.base.summary(rows, label, f"{label} at 20M"))
        panels(label, output)
        print(f"Completed {label} panels", flush=True)


if __name__ == "__main__":
    main()
