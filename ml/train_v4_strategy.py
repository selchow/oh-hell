"""V4.6 and V4.7 change only strategy width relative to compact V4.4."""
import json
from pathlib import Path
from time import perf_counter

import train_v4_pool as pool
from train_architecture import run, STEPS

screen = pool.screen
ROOT = Path("checkpoints/v4-strategy")
OUTPUT = Path("results/v4-strategy")
WIDTHS = {"w192": 192, "w128": 128}


def plan():
    jobs = {}
    compact = screen.plan()
    for i, seed in enumerate(screen.SEEDS):
        for name in (WIDTHS if not i else reversed(WIDTHS)):
            args = compact[f"compact-{seed}"].copy()
            args[args.index("--net-width")+1] = str(WIDTHS[name])
            args[args.index("--save-path")+1] = str(ROOT / name / str(seed) / "model.zip")
            jobs[f"{name}-{seed}"] = args
    return jobs


def evaluate(seed, times):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    pool.verify(seed)
    checks = {}
    for step in STEPS:
        path = ROOT / "w192" / str(seed) / f"model_{step * 1_000_000}.zip"
        _, checks[str(path)] = checked_model(path)
    report = screen.prior.base.compare(
        seed, root=ROOT / "w128", variant="w128", mid_seed=screen.MID, final_seed=screen.FINAL,
        references={"card256": screen.prior.ROOT, "compact": pool.COMPACT, "w192": ROOT / "w192"})
    report["checks"].update(checks)
    report["training_seconds"] = times
    return report


def summary(rows):
    text = screen.prior.base.summary(rows, "w128", "V4 strategy width at 20M")
    lines = ["## Against V3-A relative to compact (256)", "",
             "| Seed | Width | Training min | Δ points | Δ win share (pp) | Δ exact (pp) |",
             "|---|---|---|---|---|---|"]
    for row in rows:
        table = row["tournaments"]["v3a-20m"]
        ref = table["compact"]
        for name, width in WIDTHS.items():
            model = table[name]
            delta = model["score"]["mean"] - ref["score"]["mean"]
            win = model["win_share"]["mean"] - ref["win_share"]["mean"]
            exact = model["rounds"]["exact"] - ref["rounds"]["exact"]
            minutes = row["training_seconds"][name]/60
            lines.append(f"| {row['training_seed']} | {width} | {minutes:.1f} | {delta:+.2f} | "
                         f"{100*win:+.2f} | {100*exact:+.2f} |")
    return text + "\n" + "\n".join(lines) + "\n"


def main():
    if screen.plan() != json.loads((screen.ROOT/"plan.json").read_text()):
        raise ValueError("V4.4 settings changed")
    for seed in screen.SEEDS:
        pool.verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    for name in WIDTHS:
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
        if all(f"{k}-{seed}" in codes for k in WIDTHS):
            report = evaluate(int(seed), {k: elapsed[f"{k}-{seed}"] for k in WIDTHS})
            with (OUTPUT/f"{seed}.json").open("x") as f:
                json.dump(report, f, indent=2)
            rows.append(report)
            (OUTPUT/"README.md").write_text(summary(rows))
            print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
