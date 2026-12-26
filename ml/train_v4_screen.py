"""Two-seed screen of encoder depth and strategy width relative to V4.1."""
import json
from pathlib import Path
from time import perf_counter

import train_card_width as prior
import train_suit_width as controls
from train_architecture import run, STEPS

ROOT = Path("checkpoints/v4-screen")
OUTPUT = Path("results/v4-screen")
SEEDS = (55, 56)
VARIANTS = ("deep", "compact")
MID, FINAL = 1_250_000, 1_260_000


def plan(root=ROOT):
    jobs = {}
    original = prior.plan()
    for i, seed in enumerate(SEEDS):
        for name in (VARIANTS if not i else VARIANTS[::-1]):
            args = original[str(seed)].copy()
            args[args.index("--save-path")+1] = str(root/name/str(seed)/"model.zip")
            if name == "deep":
                args += ["--suit-depth", "2"]
            else:
                args[args.index("--net-width")+1] = "256"
            jobs[f"{name}-{seed}"] = args
    return jobs


def evaluate(seed, times, root=ROOT, **kwargs):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    controls.verify(seed)
    checks = {}
    for step in STEPS:
        path = root/"deep"/str(seed)/f"model_{step*1_000_000}.zip"
        _, checks[str(path)] = checked_model(path)
    report = prior.base.compare(seed, root=root/"compact", variant="compact",
                                references={"card256": prior.ROOT, "deep": root/"deep"},
                                mid_seed=MID, final_seed=FINAL, **kwargs)
    report["checks"].update(checks)
    report["training_seconds"] = times
    return report


def summary(rows):
    text = prior.base.summary(rows, "compact", "V4.3 and V4.4 screen at 20M")
    lines = ["## Changes from V4.1 against V3-A", "",
             "card256 is V4.1. Deep is V4.3 with two suit layers. Compact is V4.4 with "
             "256-wide strategy layers. Two training seeds give preliminary evidence only.", "",
             "| Seed | Model | Training min | Δ points | Δ win share (pp) | Δ bid accuracy (pp) | Δ points 7–10 |",
             "|---|---|---:|---:|---:|---:|---:|"]
    for r in rows:
        table = r["tournaments"]["v3a-20m"]
        ref = table["card256"]
        for label in VARIANTS:
            model = table[label]
            elapsed = r["training_seconds"][label]/60
            points = model["score"]["mean"] - ref["score"]["mean"]
            wins = model["win_share"]["mean"] - ref["win_share"]["mean"]
            bids = model["rounds"]["exact"] - ref["rounds"]["exact"]
            late = sum(v["points"]-ref["by_size"][k]["points"]
                       for k,v in model["by_size"].items() if int(k)>=7)
            lines.append(f"| {r['training_seed']} | {label} | {elapsed:.1f} | {points:+.2f} | "
                         f"{wins*100:+.2f} | {bids*100:+.2f} | {late:+.2f} |")
    return text + "\n" + "\n".join(lines) + "\n"


def main():
    if prior.plan() != json.loads((prior.ROOT/"plan.json").read_text()):
        raise ValueError("V4.1 settings changed")
    for seed in SEEDS:
        controls.verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    for name in VARIANTS:
        (ROOT/name).mkdir()
    jobs = plan()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, elapsed, rows = {}, {}, []
    for job, args in jobs.items():
        name, seed = job.split("-")
        start = perf_counter()
        codes[job] = run((job, args))
        elapsed[job] = perf_counter()-start
        (ROOT/"exit-codes.json").write_text(json.dumps(codes))
        (ROOT/"wall-seconds.json").write_text(json.dumps(elapsed))
        if codes[job]:
            raise SystemExit(f"Check {job} training log")
        if all(f"{k}-{seed}" in codes for k in VARIANTS):
            report = evaluate(int(seed), {k: elapsed[f"{k}-{seed}"] for k in VARIANTS})
            with (OUTPUT/f"{seed}.json").open("x") as f:
                json.dump(report, f, indent=2)
            rows.append(report)
            (OUTPUT/"README.md").write_text(summary(rows))
            print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
