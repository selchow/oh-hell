"""Matched V4 screen with the original and suit-averaged four-worker controls."""
import json
from pathlib import Path
from statistics import mean
from time import perf_counter

import train_multicore as control
from train_architecture import STEPS, run
from train_history import verify
from report_counts import interval
from report_metrics import outcome_table

ROOT = Path("checkpoints/v4-suits")
OUTPUT = Path("results/v4-suits")
SEEDS = control.SEEDS
MID, FINAL = 1_180_000, 1_190_000


def plan():
    jobs = {}
    original = control.plan()
    for seed in SEEDS:
        args = original[f"workers4-{seed}"].copy()
        args[args.index("--save-path")+1] = str(ROOT / str(seed) / "model.zip")
        jobs[str(seed)] = args + ["--suit-policy"]
    return jobs


def compare(seed, matches=2000, midpoint=1000, samples=2000, *,
            root=ROOT, mid_seed=MID, final_seed=FINAL, variant=None, references=None):
    import torch
    from evaluate import load
    from evaluate_architecture import study
    from evaluate_environments import checked_model, PRIMARY
    from evaluate_suit_average import SuitAverage
    from oh_hell.evaluation import OnnxAgent, tournament
    from oh_hell.scenarios import evaluate

    torch.set_num_threads(1)
    folder = verify(seed)
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, checks, milestones = {}, {}, {}
    for step in STEPS:
        stem = f"model_{step * 1_000_000}"
        path = root / str(seed) / f"{stem}.zip"
        model, checks[str(path)] = checked_model(path)
        paths = {"original": folder / f"{stem}.onnx", "v4": model}
        if variant:
            paths["v4"] = ROOT / str(seed) / f"{stem}.onnx"
            for label, directory in (references or {}).items():
                if label in paths or label in (variant, "averaged"):
                    raise ValueError(f"Duplicate policy label {label}")
                paths[label] = directory / str(seed) / f"{stem}.onnx"
            paths[variant] = model
        agents = {k: load(str(p), hashes) for k, p in paths.items()}
        milestones[step] = evaluate(agents, cases, 800000)
        agents["averaged"] = OnnxAgent(SuitAverage(agents["original"].policy))
        if step == 10:
            mid = tournament(agents, load(PRIMARY, hashes), midpoint, mid_seed)
    report = study(seed, paths, hashes, cases, matches, samples, final_seed,
                   tournament_only={"averaged": agents["averaged"]})
    report.update(checks=checks, milestones=milestones, midpoint=mid,
                  midpoint_seed=mid_seed, midpoint_matches=midpoint)
    return report


def summary(rows, candidate="v4", title="V4 shared suits at 20M"):
    controls = list(next(iter(rows[0]["tournaments"].values())))
    controls.remove(candidate)
    refs = [k for k in reversed(controls) if k not in ("original", "averaged")] + ["original", "averaged"]
    lines = ["# " + title, "",
             " · ".join(f"[Seed {r['training_seed']}]({r['training_seed']}.json)" for r in rows)]
    lines += outcome_table(rows)
    if len(rows) == len(SEEDS):
        lines += ["", f"## {candidate.upper()} minus each reference", "",
                  "Approximate 95% intervals over four training seeds on fixed deals.", "",
                  "| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |",
                  "|---|---|---:|---:|---:|---:|"]
        for name in rows[0]["tournaments"]:
            tables = [r["tournaments"][name] for r in rows]
            for ref in refs:
                points = interval([t[candidate]["score"]["mean"]-t[ref]["score"]["mean"] for t in tables])
                win = mean(t[candidate]["win_share"]["mean"]-t[ref]["win_share"]["mean"] for t in tables)
                bid = mean(t[candidate]["rounds"]["exact"]-t[ref]["rounds"]["exact"] for t in tables)
                late = mean(sum(t[candidate]["by_size"][n]["points"] - t[ref]["by_size"][n]["points"]
                                for n in t[ref]["by_size"] if 7 <= int(n) <= 10) for t in tables)
                lines.append(f"| {name} | {ref} | {points} | {100*win:+.2f} | {100*bid:+.2f} | {late:+.2f} |")
    mid = [dict(training_seed=r["training_seed"], tournaments={"v3a-20m": r["midpoint"]}) for r in rows]
    lines += outcome_table(mid, title="10M against V3-A")
    lines += ["", "## Middle trump / ace discard", "",
              "| Seed | Model | 2M | 5M | 10M | 15M | 20M |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        for key in r["milestones"][next(iter(r["milestones"]))]:
            pairs = [" / ".join(t[key]["cases"][i]["choice"] for i in (-1, -2))
                     for t in r["milestones"].values()]
            lines.append(f"| {r['training_seed']} | {key} | " + " | ".join(pairs) + " |")
    return "\n".join(lines)+"\n"


def main():
    if control.plan() != json.loads((control.ROOT/"plan.json").read_text()):
        raise ValueError("Prior training settings changed")
    jobs = plan()
    for seed in SEEDS:
        verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(jobs, indent=2))
    codes, rows = {}, []
    for seed in SEEDS:
        start = perf_counter()
        codes[str(seed)] = run((str(seed), jobs[str(seed)]))
        elapsed = perf_counter()-start
        (ROOT/"exit-codes.json").write_text(json.dumps(codes))
        if codes[str(seed)]:
            raise SystemExit(f"Check {seed}/train.log")
        report = compare(seed)
        report["training_seconds"] = elapsed
        with (OUTPUT/f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT/"README.md").write_text(summary(rows))
        print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
