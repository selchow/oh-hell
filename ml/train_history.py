"""Completed cards by opponent vs frozen four-worker 20M controls. Run from ml/."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

import train_multicore as control
from train_architecture import STEPS, run
from report_metrics import outcome_table
from report_counts import interval

ROOT = Path("checkpoints/history")
OUTPUT = Path("results/history")
SEEDS = control.SEEDS
MID, FINAL = 1_150_000, 1_160_000


def plan():
    original = control.plan()
    jobs = {}
    for seed in SEEDS:
        args = original[f"workers4-{seed}"].copy()
        args[args.index("--save-path")+1] = str(ROOT / str(seed) / "model.zip")
        jobs[str(seed)] = args + ["--include-history"]
    return jobs


def verify(seed):
    record = json.loads((control.OUTPUT / f"{seed}.json").read_text())
    folder = control.ROOT / f"workers4-{seed}"
    for step in STEPS:
        path = folder / f"model_{step * 1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
            raise ValueError(f"Changed control {path}")
    return folder


def compare(seed, matches=2000, midpoint=1000, samples=2000):
    import torch
    from evaluate import load
    from evaluate_architecture import study
    from evaluate_environments import checked_model, PRIMARY
    from oh_hell.evaluation import OnnxAgent, tournament
    from oh_hell.scenarios import evaluate

    torch.set_num_threads(1)
    folder = verify(seed)
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, checks, milestones = {}, {}, {}
    for step in STEPS:
        stem = f"model_{step * 1_000_000}"
        path = ROOT / str(seed) / f"{stem}.zip"
        model, checks[str(path)] = checked_model(path)
        paths = {"baseline": folder / f"{stem}.onnx", "history": model}
        agents = {k: load(str(p), hashes) for k, p in paths.items()}
        agents["hidden"] = OnnxAgent(agents["history"].policy, hide_history=True)
        milestones[step] = evaluate(agents, cases, 800000)
        if step == 10:
            mid = tournament(agents, load(PRIMARY, hashes), midpoint, MID)
    report = study(seed, paths, hashes, cases, matches, samples, FINAL)
    # Same deals, candidate seats and opponents. Only the new inputs are blanked.
    hidden = tournament({"hidden": agents["hidden"]}, load(PRIMARY, hashes), matches, FINAL)
    report.update(checks=checks, milestones=milestones, midpoint=mid,
                  midpoint_seed=MID, midpoint_matches=midpoint, hidden_v3a=hidden["hidden"])
    return report


def summary(rows):
    lines = ["# Completed cards by opponent at 20M", "",
             " · ".join(f"[Seed {r['training_seed']}]({r['training_seed']}.json)" for r in rows)]
    lines += outcome_table(rows)
    lines += ["", "## History minus baseline", "",
              "Approximate 95% intervals over four training seeds on shared deals.", "",
              "| Opponents | Δ points [95%] | Δ win share (pp) | Δ bid accuracy (pp) | Δ points 7–10 |",
              "|---|---:|---:|---:|---:|"]
    for name in rows[0]["tournaments"]:
        tables = [r["tournaments"][name] for r in rows]
        points = interval([t["history"]["paired_points"]["mean"] for t in tables])
        win = mean(t["history"]["paired_win_share"]["mean"] for t in tables)
        bid = mean(t["history"]["rounds"]["exact"] - t["baseline"]["rounds"]["exact"] for t in tables)
        late = mean(sum(t["history"]["by_size"][n]["points"] - t["baseline"]["by_size"][n]["points"]
                        for n in t["history"]["by_size"] if 7 <= int(n) <= 10) for t in tables)
        lines.append(f"| {name} | {points} | {100*win:+.2f} | {100*bid:+.2f} | {late:+.2f} |")
    for key, title in [("midpoint", "10M against V3-A"), ("hidden_v3a", "20M against V3-A")]:
        subset = []
        for r in rows:
            table = r[key] if key == "midpoint" else dict(r["tournaments"]["v3a-20m"], hidden=r[key])
            subset.append(dict(training_seed=r["training_seed"], tournaments={"v3a-20m": table}))
        lines += outcome_table(subset, title=title)
    lines += ["", "Hidden zeros the trained history inputs at inference. This tests sensitivity "
              "to missing information under an unusual input distribution."]
    return "\n".join(lines) + "\n"


def main():
    if control.plan() != json.loads((control.ROOT / "plan.json").read_text()):
        raise ValueError("Prior training settings changed")
    jobs = plan()
    for seed in SEEDS:
        verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Use fresh paths for history experiments")
    ROOT.mkdir()
    OUTPUT.mkdir()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    codes, rows = {}, []
    for seed in SEEDS:
        codes[str(seed)] = run((str(seed), jobs[str(seed)]))
        (ROOT / "exit-codes.json").write_text(json.dumps(codes))
        if codes[str(seed)]:
            raise SystemExit(f"Check seed {seed} log")
        report = compare(seed)
        with (OUTPUT / f"{seed}.json").open("x") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        rows.append(report)
        print(f"Completed seed {seed}", flush=True)
    (OUTPUT / "README.md").write_text(summary(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-name", default="history", help="Fresh study folder under checkpoints/ and results/")
    name = parser.parse_args().run_name
    if not name or Path(name).name != name or name == "..":
        parser.error("Use a single directory name")
    ROOT, OUTPUT = Path("checkpoints") / name, Path("results") / name
    main()
