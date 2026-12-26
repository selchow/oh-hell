"""Learning curves and independent final matches for the 60M paired study."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from report_metrics import outcome_table
from statistics import mean
import subprocess
import sys

from evaluate import load
from evaluate_architecture import OPPONENTS, study
from oh_hell.evaluation import tournament
from oh_hell.scenarios import evaluate
from train_long import ROOT, OUTPUT, SEEDS, STEPS, NETS, plan

CURVE_SEED = 1_050_000
FINAL_SEED = 1_060_000
PRIMARY = "v3a-20m"


def run(seed, *, curve_matches=1000, final_matches=3000, samples=2000):
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, milestones, curve = {}, {}, {}
    opponent = load(PRIMARY, hashes)
    for step in STEPS:
        agents, paths = {}, {}
        for name in NETS:
            path = ROOT / f"{name}-{seed}" / f"model_{step * 1_000_000}.zip"
            model = path.with_suffix(".onnx")
            if model.exists():
                raise FileExistsError(model)
            subprocess.run([sys.executable, "export_onnx.py", "--checkpoint", path,
                            "--output", model], check=True)
            paths[name] = model
            agents[name] = load(str(model), hashes)
        milestones[step] = evaluate(agents, cases, 800000)
        if step >= 20:
            curve[step] = tournament(agents, opponent, curve_matches, CURVE_SEED)
            print(f"Seed {seed} finished {step}M curve", flush=True)
    report = study(seed, paths, hashes, cases, final_matches, samples, FINAL_SEED)
    report.update(milestones=milestones, curve=curve, curve_seed=CURVE_SEED,
                  curve_matches=curve_matches)
    with (OUTPUT / f"{seed}.json").open("x") as out:
        json.dump(report, out, indent=2, ensure_ascii=False)
    return report


def summary(reports):
    lines = ["# Plain three vs residual five at 60M", "",
             " · ".join(f"[Seed {s}]({s}.json)" for s in SEEDS), "",
             "Differences are residual five minus plain three. Per-seed intervals reflect "
             "deal variation only. Two training seeds give limited evidence about repeatability.", "",
             "## Independent final comparison", "",
             "| Opponents | Seed | Plain | Residual | Δ points [95%] | Δ win share (pp) | Δ points in 7–10 |",
             "|---|---|---:|---:|---:|---:|---:|"]
    for opp in OPPONENTS:
        gaps = []
        for report in reports:
            t = report["tournaments"][opp]
            a, b = t["plain3"], t["residual5"]
            gap = b["paired_points"]
            gaps.append(gap["mean"])
            lo, hi = gap["ci95"]
            long_gap = sum(b["by_size"][str(n)]["points"] - a["by_size"][str(n)]["points"]
                           for n in range(7, 11))
            lines.append(f"| {opp} | {report['training_seed']} | {a['score']['mean']:.2f} | "
                         f"{b['score']['mean']:.2f} | {gap['mean']:+.2f} [{lo:+.2f}, {hi:+.2f}] | "
                         f"{100*b['paired_win_share']['mean']:+.2f} | {long_gap:+.2f} |")
        lines.append(f"| {opp} | Mean Δ | | | {mean(gaps):+.2f} | | |")
    lines += outcome_table(reports)
    lines += ["", "## Fixed deals against frozen V3-A", "",
              "| Step | Seed | Plain | Residual | Δ points |", "|---|---|---:|---:|---:|"]
    for r in reports:
        for step, t in r["curve"].items():
            a, b = t["plain3"], t["residual5"]
            lines.append(f"| {step}M | {r['training_seed']} | {a['score']['mean']:.2f} | "
                         f"{b['score']['mean']:.2f} | {b['paired_points']['mean']:+.2f} |")
    lines += ["", "## Middle trump / ace discard", "",
              "| Seed | Network | " + " | ".join(f"{s}M" for s in STEPS) + " |",
              "|---|" + "---|" * (len(STEPS)+1)]
    for r in reports:
        for key in NETS:
            moves = [" / ".join(m[key]["cases"][i]["choice"] for i in (-1, -2))
                     for m in r["milestones"].values()]
            lines.append(f"| {r['training_seed']} | {key} | " + " | ".join(moves) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    jobs = plan()
    if json.loads((ROOT / "plan.json").read_text()) != jobs:
        sys.exit("Training plan changed")
    if json.loads((ROOT / "exit-codes.json").read_text()) != dict.fromkeys(jobs, 0):
        sys.exit("Check training exits")
    OUTPUT.mkdir()
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, SEEDS))
    reports = [json.loads((OUTPUT / f"{s}.json").read_text()) for s in SEEDS]
    (OUTPUT / "README.md").write_text(summary(reports))
