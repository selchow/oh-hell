"""Re-score each saved depth control alongside its matched residual model."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from report_metrics import outcome_table
from statistics import mean
import subprocess
import sys

from evaluate import load
from evaluate_architecture import OPPONENTS, study
from oh_hell.scenarios import evaluate
from report_counts import interval
from train_residual import (ROOT, OUTPUT, DEPTH_ROOT, DEPTH_SEEDS, DEPTHS, STEPS,
                            check_controls, model_path, residual_plan)

MATCH_SEED = 1_030_000


def run_pair(job, *, matches=1000, samples=2000):
    depth, seed = job
    key = f"d{depth}"
    control = check_controls(seed)
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, history = {}, {}
    for step in STEPS:
        model = model_path(ROOT, depth, seed, step)
        if model.exists():
            raise FileExistsError(model)
        subprocess.run([sys.executable, "export_onnx.py", "--checkpoint",
                        model.with_suffix(".zip"), "--output", model], check=True)
        agent = load(str(model), hashes)
        history[step] = evaluate({"residual": agent}, cases, 800000)["residual"]
    paths = {"plain": model_path(DEPTH_ROOT, depth, seed, 20), "residual": model}
    report = study(seed, paths, hashes, cases, matches, samples, MATCH_SEED)
    report["depth"] = depth
    report["milestones"] = {"plain": control["milestones"][key], "residual": history}
    with (OUTPUT / f"{key}-{seed}.json").open("x") as out:
        json.dump(report, out, ensure_ascii=False, indent=2)
    return report


def summary(reports):
    lines = ["# Residual connections at 20M", "",
             "Residual minus plain at equal depth. Approximate 95% intervals across four paired "
             "training seeds, conditional on shared deals. Win share changes are percentage points. "
             "Long rounds sum points for hand sizes 7–10.", "",
             "| Layers | Opponents | Plain | Residual | Δ points [95%] | Δ win share | Δ long rounds |",
             "|---|---|---:|---:|---:|---:|---:|"]
    for depth in DEPTHS:
        pairs = [r for r in reports if r["depth"] == depth]
        if sorted(r["training_seed"] for r in pairs) != list(DEPTH_SEEDS):
            raise ValueError("Incomplete seed pairs")
        for opp in OPPONENTS:
            rows = [r["tournaments"][opp] for r in pairs]
            plain, residual = [mean(t[k]["score"]["mean"] for t in rows)
                               for k in ("plain", "residual")]
            gap = interval([t["residual"]["paired_points"]["mean"] for t in rows])
            wins = 100 * mean(t["residual"]["paired_win_share"]["mean"] for t in rows)
            long_gap = mean(sum(t["residual"]["by_size"][n]["points"] -
                                t["plain"]["by_size"][n]["points"] for n in t["plain"]["by_size"] if 7 <= int(n) <= 10)
                            for t in rows)
            lines.append(f"| {depth} | {opp} | {plain:.2f} | {residual:.2f} | {gap} | "
                         f"{wins:+.2f} | {long_gap:+.2f} |")
        lines += outcome_table(pairs, title=f"Match outcomes for {depth} layers")
    lines += ["", "## Middle trump / ace discard", "",
              "| Pair | Network | 2M | 5M | 10M | 15M | 20M |", "|---|---|---|---|---|---|---|"]
    for r in reports:
        name = f"d{r['depth']}-{r['training_seed']}"
        for key, history in r["milestones"].items():
            moves = [" / ".join(s["cases"][i]["choice"] for i in (-1, -2))
                     for _, s in sorted(history.items(), key=lambda item: int(item[0]))]
            lines.append(f"| [{name}]({name}.json) | {key} | " + " | ".join(moves) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    jobs = residual_plan()
    if json.loads((ROOT / "plan.json").read_text()) != jobs:
        sys.exit("Residual plan changed")
    if json.loads((ROOT / "exit-codes.json").read_text()) != dict.fromkeys(jobs, 0):
        sys.exit("Check training exits")
    OUTPUT.mkdir()
    pairs = [(d, s) for d in DEPTHS for s in DEPTH_SEEDS]
    with ThreadPoolExecutor(max_workers=2) as pool:
        reports = list(pool.map(run_pair, pairs))
    (OUTPUT / "README.md").write_text(summary(reports))
