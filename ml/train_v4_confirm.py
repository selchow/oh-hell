"""Complete matched 96- and 64-wide comparisons on seeds 57 and 58."""
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import train_v4_narrow as narrow
from train_architecture import run, STEPS
from report_counts import interval

ROOT = Path("checkpoints/v4-narrow-confirm")
OUTPUT = Path("results/v4-narrow-four")
PREVIOUS = Path("results/v4-narrow-restart")
GROUPS = {57: (96, 64), 58: (64, 96)}


def plan():
    jobs = {}
    controls = narrow.plan()
    for seed, widths in GROUPS.items():
        for width in widths:
            args = controls[f"w128-{seed}"].copy()
            args[args.index("--net-width")+1] = str(width)
            args[args.index("--save-path")+1] = str(ROOT / f"w{width}" / str(seed) / "model.zip")
            jobs[f"w{width}-{seed}"] = args
    return jobs


def verify(seed):
    narrow.references(seed)
    r = json.loads((PREVIOUS / f"{seed}.json").read_text())
    if (r["training_seed"], r["match_seed"], r["midpoint_seed"], r["matches"],
            r["midpoint_matches"]) != (seed, narrow.extra.screen.FINAL, narrow.extra.screen.MID, 2000, 1000):
        raise ValueError("Unexpected evaluation settings")
    for path, digest in r["sha256"].items():
        if path.endswith(".onnx") and sha256(Path(path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed model {path}")
    if seed in GROUPS:
        folder = Path("checkpoints/v4-narrow" if seed == 57 else "checkpoints/v4-narrow-restart") / "w128"
        for step in STEPS:
            if str(folder / str(seed) / f"model_{step*1_000_000}.onnx") not in r["sha256"]:
                raise ValueError("Unverified width 128")
        return folder


def summary(rows):
    text = narrow.extra.base.summary(rows, "w96", "Strategy widths at 20M")
    lines = ["## Matched points against V3-A", "",
             "| Seed | 96 minus 128 | 64 minus 128 | 64 minus 96 |", "|---|---:|---:|---:|"]
    diffs = []
    for row in rows:
        table = row["tournaments"]["v3a-20m"]
        a, b, c = (table[k]["score"]["mean"] for k in ("w128", "w96", "w64"))
        diffs.append((b-a, c-a, c-b))
        lines.append(f"| {row['training_seed']} | " + " | ".join(f"{v:+.3f}" for v in diffs[-1]) + " |")
    if len(rows) == 4:
        lines.append("| Mean [95% interval] | " + " | ".join(interval(d) for d in zip(*diffs)) + " |")
    return text + "\n" + "\n".join(lines) + "\n"


def main():
    for seed in narrow.GROUPS:
        verify(seed)
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    ROOT.mkdir()
    OUTPUT.mkdir()
    jobs = plan()
    (ROOT / "plan.json").write_text(json.dumps(jobs, indent=2))
    rows, codes, times = [], {}, {}
    for seed in (55, 56):
        raw = (PREVIOUS / f"{seed}.json").read_bytes()
        (OUTPUT / f"{seed}.json").write_bytes(raw)
        rows.append(json.loads(raw))
    for seed, widths in GROUPS.items():
        elapsed = {}
        for width in widths:
            label = f"w{width}"
            (ROOT / label).mkdir(exist_ok=True)
            name = f"{label}-{seed}"
            start = perf_counter()
            codes[name] = run((name, jobs[name]))
            times[name] = elapsed[label] = perf_counter()-start
            (ROOT / "exit-codes.json").write_text(json.dumps(codes))
            (ROOT / "wall-seconds.json").write_text(json.dumps(times))
            if codes[name]:
                raise SystemExit(f"Check training log for {name}")
        report = narrow.evaluate(seed, elapsed, ROOT, confirmed_128=verify(seed))
        with (OUTPUT / f"{seed}.json").open("x") as out:
            json.dump(report, out, indent=2)
        rows.append(report)
        (OUTPUT / "README.md").write_text(summary(rows))
        print(f"Completed seed {seed}", flush=True)


if __name__ == "__main__":
    main()
