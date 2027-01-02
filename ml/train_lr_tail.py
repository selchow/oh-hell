"""V4 learning-rate tails, full deterministic replays with frozen linear controls."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic
from zipfile import ZipFile

import train_encoder_final as enc
import train_v4 as base
from train_architecture import run, STEPS
from train_v4_screen import MID, FINAL

ROOT = Path("checkpoints/v4-lr-tail")
OUTPUT = Path("results/v4-lr-tail")
TAILS = ("moderate", "hold", "accelerated")
SEEDS = enc.OLD + enc.NEW


def control(seed):
    return enc.boundary if seed in enc.OLD else enc


def folder(label, seed):
    return (control(seed).ROOT/"e12" if label == "linear" else ROOT/label)/str(seed)


def plan():
    recipes = {}
    for study in (enc.boundary, enc):
        saved = json.loads((study.ROOT/"plan.json").read_text())
        if saved != study.plan():
            raise ValueError("Changed baseline plan")
        recipes.update(saved)
    jobs = {}
    for seed in SEEDS:
        for label in TAILS:
            args = recipes[f"e12-{seed}"].copy()
            args[args.index("--save-path")+1] = str(folder(label, seed)/"model.zip")
            jobs[f"{label}-{seed}"] = args + ["--lr-tail", label]
    return jobs


def verify():
    enc.verify()
    for seed in SEEDS:
        report = json.loads((control(seed).OUTPUT/"e12"/f"{seed}.json").read_text())
        if (report["training_seed"], report["midpoint_seed"], report["match_seed"]) != (seed, MID, FINAL):
            raise ValueError("Unexpected control settings")
        for step in STEPS:
            path = folder("linear", seed)/f"model_{step*1_000_000}.onnx"
            if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                raise ValueError(f"Changed control {path}")


def state_equal(candidate, reference):
    import torch

    def equal(a, b):
        if isinstance(a, torch.Tensor):
            return torch.equal(a, b)
        if isinstance(a, dict):
            return a.keys() == b.keys() and all(equal(a[k], b[k]) for k in a)
        if isinstance(a, (tuple, list)):
            return len(a) == len(b) and all(equal(x, y) for x, y in zip(a, b))
        return a == b

    with ZipFile(candidate) as c, ZipFile(reference) as r:
        return {name: equal(*(torch.load(BytesIO(z.read(name)), map_location="cpu", weights_only=True)
                              for z in (c, r))) for name in ("policy.pth", "policy.optimizer.pth")}


def evaluate(seed, labels=TAILS, root=ROOT):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    refs = {"linear": folder("linear", seed).parent}
    checks = {}
    for label in labels[:-1]:
        refs[label] = root/label
        for step in STEPS:
            path = root/label/str(seed)/f"model_{step*1_000_000}.zip"
            _, checks[str(path)] = checked_model(path)
    report = base.compare(seed, root=root/labels[-1], variant=labels[-1],
                          references=refs, mid_seed=MID, final_seed=FINAL)
    report["checks"].update(checks)
    return report


def panels(labels=TAILS, root=ROOT, output=OUTPUT, start=1_380_000, *, seeds=SEEDS):
    models = []
    for label in ("linear", *labels):
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(output/f"panel-{label}"),
               "--start", str(start)]
        for seed in seeds:
            directory = folder("linear", seed) if label == "linear" else root/label/str(seed)
            path = str(directory/"model_20000000.onnx")
            models.extend(["--model", f"{label}-{seed}", path])
            cmd.extend(["--pair", path, str(folder("linear", seed)/"model_20000000.onnx")])
        if label != "linear":
            subprocess.run(cmd, check=True)
    subprocess.run([sys.executable, "review_panel_bank.py", "--out", str(output/"tactics"), *models],
                   check=True)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    jobs = plan()
    verify()
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times, mid = [], {}, {}, {}
    for seed in SEEDS:
        for label in TAILS:
            (ROOT/label).mkdir(exist_ok=True)
            key = f"{label}-{seed}"
            start = monotonic()
            codes[key] = run((key, jobs[key]))
            times[key] = monotonic() - start
            (ROOT/"exit-codes.json").write_text(json.dumps(codes))
            (ROOT/"wall-seconds.json").write_text(json.dumps(times))
            if codes[key]:
                raise SystemExit(f"Check training log for {key}")
            mid[key] = state_equal(folder(label, seed)/"model_10000000.zip",
                                   folder("linear", seed)/"model_10000000.zip")
            (OUTPUT/"midpoint-checks.json").write_text(json.dumps(mid, indent=2))
            print(key, "10M state matches", mid[key], flush=True)
        report = evaluate(seed)
        report["training_seconds"] = {label: times[f"{label}-{seed}"] for label in TAILS}
        with (OUTPUT/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT/"README.md").write_text(base.summary(rows, "moderate", "V4 learning rate after 10M"))
        print(f"Completed seed {seed}", flush=True)
    panels()
    print("Completed learning rate panels", flush=True)


if __name__ == "__main__":
    main()
