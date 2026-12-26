"""Plain depth sweep with matched 60M schedules. Run once from ml/."""
import json
from pathlib import Path
from report_metrics import outcome_table
from time import perf_counter

from train_architecture import run
from train_long import STEPS

ROOT = Path("checkpoints/depth60")
OUTPUT = Path("results/depth60")
SEEDS = (63, 64)
DEPTHS = (3, 4, 5)
CURVE = 1_130_000
FINAL = 1_140_000


def plan():
    jobs = {}
    for i, seed in enumerate(SEEDS):
        for depth in (DEPTHS if i == 0 else DEPTHS[::-1]):
            name = f"d{depth}-{seed}"
            jobs[name] = [
                "--include-voids", "--seed", str(seed), "--timesteps", "60000000",
                "--n-envs", "32", "--sim-workers", "4",
                "--milestones", *(str(s * 1_000_000) for s in STEPS),
                "--ent-coef", "0.005", "--initial-entropy", "0.02",
                "--entropy-decay-steps", "10000000", "--lr-decay-steps", "20000000",
                "--net-depth", str(depth), "--net-width", "384",
                "--save-path", str(ROOT / name / "model.zip"),
            ]
    return jobs


def evaluate_seed(seed, curve_matches=1000, final_matches=3000, samples=2000):
    import torch
    from evaluate import load
    from evaluate_architecture import study
    from evaluate_environments import checked_model
    from oh_hell.evaluation import tournament
    from oh_hell.scenarios import evaluate

    torch.set_num_threads(1)
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, checks, milestones, curve = {}, {}, {}, {}
    opponent = load("v3a-20m", hashes)
    for step in STEPS:
        agents, paths = {}, {}
        for depth in DEPTHS:
            label = f"d{depth}"
            path = ROOT / f"{label}-{seed}" / f"model_{step * 1_000_000}.zip"
            paths[label], checks[str(path)] = checked_model(path)
            agents[label] = load(str(paths[label]), hashes)
        milestones[step] = evaluate(agents, cases, 800000)
        curve[step] = tournament(agents, opponent, curve_matches, CURVE)
        print(f"Seed {seed} finished {step}M curve", flush=True)
    report = study(seed, paths, hashes, cases, final_matches, samples, FINAL)
    report.update(milestones=milestones, curve=curve, checks=checks,
                  curve_seed=CURVE, curve_matches=curve_matches)
    with (OUTPUT / f"{seed}.json").open("x") as out:
        json.dump(report, out, indent=2, ensure_ascii=False)
    return report


def summary(reports, wall):
    lines = ["# Plain depth at 60M", "",
             "Differences are relative to three layers on shared deals. Intervals cover "
             "deal variation only. Two seeds give limited evidence about repeatability.", ""]
    lines += outcome_table(reports, {f"d{d}": f"{d} layers" for d in DEPTHS})
    lines.append("")
    for r in reports:
        seed = r["training_seed"]
        lines += [f"## [Seed {seed}]({seed}.json)", "",
                  "### Independent 60M matches", "",
                  "| Opponent | Depth | Training hours | Points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |",
                  "|---|---:|---:|---:|---:|---:|---:|"]
        for opp, table in r["tournaments"].items():
            for key, row in table.items():
                gap = row["paired_points"]
                lo, hi = gap["ci95"]
                hours = wall[f"{key}-{seed}"] / 3600
                late = sum(stats["points"] - table["d3"]["by_size"][n]["points"]
                           for n, stats in row["by_size"].items() if 7 <= int(n) <= 10)
                lines.append(f"| {opp} | {key} | {hours:.2f} | {row['score']['mean']:.2f} | "
                             f"{gap['mean']:+.2f} [{lo:+.2f}, {hi:+.2f}] | "
                             f"{100*row['paired_win_share']['mean']:+.2f} | {late:+.2f} |")
        lines += ["", "### Fixed V3-A deals and puzzle choices", "",
                  "| Steps | Depth | Points | Win share | Bid accuracy | Middle trump | Ace discard |", "|---|---|---:|---:|---:|---|---|"]
        for step, table in r["curve"].items():
            for key, row in table.items():
                cases = r["milestones"][step][key]["cases"]
                lines.append(f"| {step}M | {key} | {row['score']['mean']:.2f} | "
                             f"{row['win_share']['mean']:.2%} | {row['rounds']['exact']:.2%} | "
                             f"{cases[-1]['choice']} | {cases[-2]['choice']} |")
        warnings = [p for p, c in r["checks"].items() if "warning" in c]
        lines += ["", f"Exports requiring extra parity checks: {len(warnings)}", *warnings, ""]
    return "\n".join(lines)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh depth study paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    jobs = plan()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    codes, wall, reports = {}, {}, []
    for seed in SEEDS:
        for name, args in jobs.items():
            if not name.endswith(f"-{seed}"):
                continue
            start = perf_counter()
            codes[name] = run((name, args))
            wall[name] = perf_counter() - start
            (ROOT / "wall-seconds.json").write_text(json.dumps(wall, indent=2))
            (ROOT / "exit-codes.json").write_text(json.dumps(codes, indent=2))
            if codes[name]:
                raise SystemExit(f"Check {name}/train.log")
        reports.append(evaluate_seed(seed))
        (OUTPUT / "README.md").write_text(summary(reports, wall))


if __name__ == "__main__":
    main()
