"""V4.10–12: vary card scorer width with the V4.8 strategy fixed."""
import json
from pathlib import Path
from time import perf_counter

import train_v4 as base
import train_v4_confirm as controls
from train_architecture import run, STEPS
from train_v4_screen import MID, FINAL

ROOT = Path("checkpoints/v4-scorer")
OUTPUT = Path("results/v4-scorer")
BASELINE = Path("checkpoints/v4-narrow-restart")
GROUPS = {55: (128, 384, 512), 56: (512, 384, 128)}


def plan():
    jobs = {}
    original = controls.narrow.plan(BASELINE)
    for seed, widths in GROUPS.items():
        for width in widths:
            args = original[f"w96-{seed}"].copy()
            args[args.index("--card-width")+1] = str(width)
            args[args.index("--save-path")+1] = str(ROOT / f"card{width}" / str(seed) / "model.zip")
            jobs[f"card{width}-{seed}"] = args
    return jobs


def verify(seed):
    controls.verify(seed)
    key = f"w96-{seed}"
    saved = json.loads((BASELINE / "plan.json").read_text())
    if saved[key] != controls.narrow.plan(BASELINE)[key]:
        raise ValueError("Changed V4.8 training settings")
    report = json.loads((controls.PREVIOUS / f"{seed}.json").read_text())
    for step in STEPS:
        path = BASELINE / "w96" / str(seed) / f"model_{step * 1_000_000}.onnx"
        if str(path) not in report["sha256"]:
            raise ValueError(f"Unverified V4.8 checkpoint {path}")


def evaluate(seed, times):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    verify(seed)
    checks = {}
    refs = {"card256": BASELINE / "w96"}
    for name in ("card128", "card384"):
        for step in STEPS:
            path = ROOT / name / str(seed) / f"model_{step * 1_000_000}.zip"
            _, checks[str(path)] = checked_model(path)
        refs[name] = ROOT / name
    report = base.compare(seed, root=ROOT / "card512", variant="card512",
                          references=refs, mid_seed=MID, final_seed=FINAL)
    report["checks"].update(checks)
    report["training_seconds"] = times
    return report


def summary(rows):
    text = base.summary(rows, "card512", "Card scorer width with 96-wide strategy at 20M")
    lines = ["## Differences from V4.8 (card256) against V3-A", "",
             "| Seed | Width | Training min | Δ points | Δ win share (pp) | Δ exact (pp) |",
             "|---|---|---|---|---|---|"]
    for row in rows:
        table = row["tournaments"]["v3a-20m"]
        ref = table["card256"]
        for width in GROUPS[55]:
            name = f"card{width}"
            model = table[name]
            points = model["score"]["mean"] - ref["score"]["mean"]
            win = model["win_share"]["mean"] - ref["win_share"]["mean"]
            exact = model["rounds"]["exact"] - ref["rounds"]["exact"]
            minutes = row["training_seconds"][name]/60
            lines.append(f"| {row['training_seed']} | {width} | {minutes:.1f} | {points:+.2f} | "
                         f"{100*win:+.2f} | {100*exact:+.2f} |")
    return text + "\n" + "\n".join(lines) + "\n"


def main():
    for seed in GROUPS:
        verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    jobs = plan()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times = [], {}, {}
    for seed, widths in GROUPS.items():
        elapsed = {}
        for width in widths:
            label = f"card{width}"
            (ROOT / label).mkdir(exist_ok=True)
            name = f"{label}-{seed}"
            start = perf_counter()
            codes[name] = run((name, jobs[name]))
            times[name] = elapsed[label] = perf_counter()-start
            (ROOT / "exit-codes.json").write_text(json.dumps(codes))
            (ROOT / "wall-seconds.json").write_text(json.dumps(times))
            if codes[name]:
                raise SystemExit(f"Check training log for {name}")
        report = evaluate(seed, elapsed)
        with (OUTPUT / f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT / "README.md").write_text(summary(rows))
        print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
