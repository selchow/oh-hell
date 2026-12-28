"""Complete four matched seeds for the 12- and 8-wide encoders."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import train_encoder_boundary as boundary
from train_encoder_confirm import NEW, OLD, STEPS, run_group

ROOT = Path("checkpoints/v4-encoder-final")
OUTPUT = Path("results/v4-encoder-final")
LABELS = ("e12", "e8")


def plan():
    saved = json.loads((boundary.ROOT/"plan.json").read_text())
    if saved != boundary.plan():
        raise ValueError("Changed boundary plan")
    jobs = {}
    for label in LABELS:
        for seed in NEW:
            args = saved[f"e16-{seed}"].copy()
            args[args.index("--suit-width")+1] = label[1:]
            args[args.index("--save-path")+1] = str(ROOT/label/str(seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args
    return jobs


def verify():
    boundary.verify()
    for label, seeds in boundary.GROUPS.items():
        for seed in seeds:
            report = json.loads((boundary.OUTPUT/label/f"{seed}.json").read_text())
            for step in STEPS:
                path = boundary.ROOT/label/str(seed)/f"model_{step*1_000_000}.onnx"
                if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                    raise ValueError(f"Changed control {path}")


def model(label, seed):
    directory = ROOT/label if label in LABELS and seed in NEW else boundary.folder(label, seed)
    return str(directory/str(seed)/"model_20000000.onnx")


def panel(label, ref):
    cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/label/f"panel-vs-{ref}"),
           "--start", "1370000"]
    for seed in OLD + NEW:
        cmd.extend(["--pair", model(label, seed), model(ref, seed)])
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
    refs = {k: boundary.folder(k, NEW[0]) for k in ("e16", "e32")}
    for label in LABELS:
        run_group(ROOT, OUTPUT, label, NEW, refs, jobs, codes, times)
        print(f"Completed {label} training and tournaments", flush=True)
    for label in LABELS:
        for ref in ("e16", "e32"):
            panel(label, ref)
    panel("e8", "e12")
    cmd = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for label in (*refs, *LABELS):
        for seed in OLD + NEW:
            cmd.extend(["--model", f"{label}-{seed}", model(label, seed)])
    subprocess.run(cmd, check=True)
    print("Completed final encoder panels", flush=True)


if __name__ == "__main__":
    main()
