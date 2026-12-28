"""Replicate 16 versus 32, then test 12 and 8 against the frozen 16."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import train_encoder_confirm as prior

ROOT = Path("checkpoints/v4-encoder-boundary")
OUTPUT = Path("results/v4-encoder-boundary")
GROUPS = {"e16": prior.NEW, "e12": prior.OLD, "e8": prior.OLD}


def reference(label):
    return "e32" if label == "e16" else "e16"


def plan():
    original = prior.plan()
    if json.loads((prior.ROOT/"plan.json").read_text()) != original:
        raise ValueError("Changed encoder controls")
    jobs = {}
    for label, seeds in GROUPS.items():
        for seed in seeds:
            args = original[f"{reference(label)}-{seed}"].copy()
            args[args.index("--suit-width")+1] = label[1:]
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args
    return jobs


def verify():
    prior.check_controls()
    for label in ("e32", "e16"):
        for seed in prior.seeds(label):
            report = json.loads((prior.OUTPUT/label/f"{seed}.json").read_text())
            for step in prior.STEPS:
                path = prior.ROOT/label/str(seed)/f"model_{step*1_000_000}.onnx"
                if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                    raise ValueError(f"Changed control {path}")


def folder(label, seed):
    if label == "e32" and seed in prior.OLD:
        return prior.screen.ROOT/label
    if label in ("e16", "e32") and seed in prior.seeds(label):
        return prior.ROOT/label
    return ROOT/label


def panel(label, ref, seeds):
    cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/label/f"panel-vs-{ref}"),
           "--start", "1360000"]
    for seed in seeds:
        suffix = Path(str(seed))/"model_20000000.onnx"
        cmd.extend(["--pair", str(folder(label, seed)/suffix), str(folder(ref, seed)/suffix)])
    subprocess.run(cmd, check=True)


def tactics():
    cmd = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for label in ("e32", *GROUPS):
        for seed in (prior.OLD + prior.NEW if label in ("e32", "e16") else prior.OLD):
            cmd.extend(["--model", f"{label}-{seed}", str(folder(label, seed)/str(seed)/"model_20000000.onnx")])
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
    for label, seeds in GROUPS.items():
        refs = {"e32": folder("e32", seeds[0])}
        if label != "e16":
            refs["e16"] = folder("e16", seeds[0])
        prior.run_group(ROOT, OUTPUT, label, seeds, refs, jobs, codes, times)
        panel(label, reference(label), prior.OLD + prior.NEW if label == "e16" else seeds)
        print(f"Completed {label} panel", flush=True)
    tactics()
    print("Completed encoder boundary", flush=True)


if __name__ == "__main__":
    main()
