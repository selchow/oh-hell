"""Confirm strategy width 128 and screen widths 96 and 64 on matched deals."""
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import train_v4_extend as extra
import train_v4_strategy as prior
from train_architecture import STEPS, run
from report_metrics import outcome_table
from report_counts import interval

ROOT = Path("checkpoints/v4-narrow")
OUTPUT = Path("results/v4-narrow")
GROUPS = {57: (128,), 58: (128,), 55: (96, 64), 56: (64, 96)}


def plan(root=ROOT):
    jobs = {}
    controls = extra.screen.prior.plan()
    for seed, widths in GROUPS.items():
        for width in widths:
            args = controls[str(seed)].copy()
            args[args.index("--net-width")+1] = str(width)
            args[args.index("--save-path")+1] = str(root / f"w{width}" / str(seed) / "model.zip")
            jobs[f"w{width}-{seed}"] = args
    return jobs


def references(seed):
    extra.screen.controls.verify(seed)
    confirm = seed in extra.EXTRA
    folder = extra.OUTPUT if confirm else prior.OUTPUT
    report = json.loads((folder / f"{seed}.json").read_text())
    if (report["training_seed"], report["match_seed"], report["midpoint_seed"],
            report["matches"], report["midpoint_matches"]) != (seed, extra.screen.FINAL, extra.screen.MID, 2000, 1000):
        raise ValueError("Mismatched evaluation settings")
    refs = {"compact": extra.ROOT / "compact" if confirm else prior.pool.COMPACT}
    if not confirm:
        refs["w128"] = prior.ROOT / "w128"
    for directory in refs.values():
        for step in STEPS:
            path = directory / str(seed) / f"model_{step * 1_000_000}.onnx"
            if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                raise ValueError(f"Changed control {path}")
    return refs


def evaluate(seed, times, root=ROOT, *, confirmed_128=None):
    import torch
    from evaluate_environments import checked_model
    torch.set_num_threads(1)
    refs = references(seed)
    checks = {}
    candidate = "w128" if seed in extra.EXTRA else "w64"
    if confirmed_128 is not None:
        refs["w128"] = confirmed_128
        candidate = "w64"
    if candidate == "w64":
        for step in STEPS:
            path = root / "w96" / str(seed) / f"model_{step * 1_000_000}.zip"
            _, checks[str(path)] = checked_model(path)
        refs["w96"] = root / "w96"
    report = extra.base.compare(seed, root=root / candidate, variant=candidate,
                                references=refs, mid_seed=extra.screen.MID, final_seed=extra.screen.FINAL)
    report["checks"].update(checks)
    report["training_seconds"] = times
    return report


def summary(output=OUTPUT):
    rows = [json.loads((output / f"{seed}.json").read_text()) for seed in sorted(GROUPS)]
    common = ("original", "compact", "w128", "averaged")
    matched = [dict(training_seed=r["training_seed"], tournaments={
        opp: {k: table[k] for k in common} for opp, table in r["tournaments"].items()}) for r in rows]
    lines = ["# Strategy width confirmation", "",
             " · ".join(f"[Seed {s}]({s}.json)" for s in sorted(GROUPS)), *outcome_table(matched)]
    delta = [t["w128"]["score"]["mean"] - t["compact"]["score"]["mean"]
             for t in (r["tournaments"]["v3a-20m"] for r in rows)]
    lines += ["", "128 minus 256 points against V3-A with approximate 95% interval across four seeds on fixed deals "
              + interval(delta), "", extra.base.summary(rows[:2], "w64", "Narrower widths on seeds 55 and 56")]
    return "\n".join(lines)


def verified_seed57():
    if json.loads((ROOT / "plan.json").read_text()) != plan():
        raise ValueError("Interrupted training settings changed")
    if json.loads((ROOT / "exit-codes.json").read_text()).get("w128-57") != 0:
        raise ValueError("Seed 57 did not finish")
    saved = (OUTPUT / "57.json").read_bytes()
    report = json.loads(saved)
    if (report["training_seed"], report["matches"], report["match_seed"]) != (57, 2000, extra.screen.FINAL):
        raise ValueError("Mismatched seed 57 evaluation")
    for step in STEPS:
        path = ROOT / "w128" / "57" / f"model_{step * 1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
            raise ValueError(f"Changed checkpoint {path}")
    return saved


def main(reuse_57=False):
    saved = verified_seed57() if reuse_57 else None
    root = ROOT.with_name("v4-narrow-restart") if reuse_57 else ROOT
    output = OUTPUT.with_name("v4-narrow-restart") if reuse_57 else OUTPUT
    if prior.plan() != json.loads((prior.ROOT / "plan.json").read_text()):
        raise ValueError("Changed width controls")
    for seed in GROUPS:
        references(seed)
    if root.exists() or output.exists():
        raise FileExistsError("Choose fresh paths")
    root.mkdir()
    output.mkdir()
    jobs = plan(root)
    if saved is not None:
        (output / "57.json").write_bytes(saved)
        del jobs["w128-57"]
    (root / "plan.json").write_text(json.dumps(jobs, indent=2))
    codes, times = {}, {}
    for seed, widths in GROUPS.items():
        if saved is not None and seed == 57:
            print("Reusing verified seed 57", flush=True)
            continue
        elapsed = {}
        for width in widths:
            label = f"w{width}"
            (root / label).mkdir(exist_ok=True)
            job = f"{label}-{seed}"
            start = perf_counter()
            codes[job] = run((job, jobs[job]))
            times[job] = elapsed[label] = perf_counter()-start
            (root / "exit-codes.json").write_text(json.dumps(codes))
            (root / "wall-seconds.json").write_text(json.dumps(times))
            if codes[job]:
                raise SystemExit(f"Check training log for {job}")
        report = evaluate(seed, elapsed, root)
        with (output / f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        print(f"Completed seed {seed}", flush=True)
    (output / "README.md").write_text(summary(output))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse-57", action="store_true")
    main(parser.parse_args().reuse_57)
