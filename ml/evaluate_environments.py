"""Compare environment counts on shared games and record time to fixed milestones."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from report_metrics import outcome_table
import re
from statistics import mean
from tempfile import TemporaryDirectory

from evaluate import load
from evaluate_architecture import OPPONENTS, study
from oh_hell.evaluation import tournament
from oh_hell.scenarios import evaluate
from report_counts import interval
from train_environments import ROOT, OUTPUT, SEEDS, STEPS, COUNTS, plan

PRIMARY = "v3a-20m"
MID_SEED = 1_070_000
FINAL_SEED = 1_080_000


def elapsed(log):
    times = {int(k)*1000: float(seconds) for k, seconds in re.findall(
        r"^\s*(\d+)k\s*\|\s*([0-9.]+)s", log.read_text(), re.MULTILINE)}
    return {s: times[s*1_000_000] for s in STEPS}


def checked_model(path):
    # Export in isolation. A failed check must not leave an unverified model
    # in the results directory or replace an existing checkpoint.
    from export_onnx import (MaskablePPO, extract_actor_net, export_actor_to_onnx,
                             verify_onnx_parity, generate_parity_fixtures, masked_softmax)
    import numpy as np
    import torch

    actor = extract_actor_net(MaskablePPO.load(str(path), device="cpu"))
    target = path.with_suffix(".onnx")
    with TemporaryDirectory(dir=path.parent) as tmp:
        model = export_actor_to_onnx(actor, Path(tmp) / target.name)
        try:
            check = dict(max_diff=verify_onnx_parity(actor, model))
        except AssertionError as exc:
            # As in the 60M diagnostic, require both a bounded numerical
            # difference and agreement on legal actions. Flag for review.
            check = dict(warning=str(exc), max_diff=verify_onnx_parity(actor, model, atol=2e-5))
            fixtures = generate_parity_fixtures(model, 2048)
            gap = 0.
            with torch.inference_mode():
                for f in fixtures:
                    x = torch.tensor(f["expectedObs"], dtype=torch.float32)
                    probs = masked_softmax(actor(x).numpy(), np.array(f["expectedMask"]))
                    gap = max(gap, float(np.abs(probs-f["expectedProbs"]).max()))
                    if np.argmax(probs) != f["expectedBestAction"] or gap > 1e-4:
                        raise ValueError(f"Legal move parity failed for {path}") from exc
            check.update(legal_cases=len(fixtures), max_probability_gap=gap)
            print(path, check, flush=True)
        if target.exists():
            if target.read_bytes() != model.read_bytes():
                raise FileExistsError(target)
        else:
            target.hardlink_to(model)
    return target, check


def run(seed, matches=2000, midpoint=1000, samples=2000, *, root=ROOT, output=OUTPUT,
        labels=tuple(f"env{count}" for count in COUNTS), mid_seed=MID_SEED, final_seed=FINAL_SEED):
    import torch
    torch.set_num_threads(1)
    cases = json.loads(Path("scenarios.json").read_text())
    hashes, history, times, checks = {}, {}, {}, {}
    for label in labels:
        times[label] = elapsed(root / f"{label}-{seed}" / "train.log")
    for step in STEPS:
        agents, paths = {}, {}
        for label in times:
            folder = root / f"{label}-{seed}"
            path = folder / f"model_{step*1_000_000}.zip"
            paths[label], checks[str(path)] = checked_model(path)
            agents[label] = load(str(paths[label]), hashes)
        history[step] = evaluate(agents, cases, 800000)
        if step == 10:
            mid = tournament(agents, load(PRIMARY, hashes), midpoint, mid_seed)
    result = study(seed, paths, hashes, cases, matches, samples, final_seed)
    result.update(seconds=times, milestones=history, checks=checks,
                  midpoint=mid, midpoint_seed=mid_seed, midpoint_matches=midpoint)
    with (output / f"{seed}.json").open("x") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)


def summary(rows, *, keys=("env8", "env32"), labels=("8", "32"), title="Eight vs 32 environments",
            load="under concurrent load"):
    baseline, candidate = keys
    left, right = labels
    lines = [f"# {title}", "",
             " · ".join(f"[Seed {s}]({s}.json)" for s in SEEDS), "",
             f"Differences are {right} minus {left}. Approximate 95% intervals use the four "
             "paired training seeds, conditional on the shared deals.", "",
             f"| Seed | {left} min to 20M | {right} min to 20M | Time saved | Δ points 10M | Δ points 20M |",
             "|---|---:|---:|---:|---:|---:|"]
    for r in rows:
        a, b = [r["seconds"][k]["20"]/60 for k in keys]
        mid = r["midpoint"][candidate]["paired_points"]["mean"]
        end = r["tournaments"][PRIMARY][candidate]["paired_points"]["mean"]
        lines.append(f"| {r['training_seed']} | {a:.1f} | {b:.1f} | {1-b/a:.1%} | {mid:+.2f} | {end:+.2f} |")
    lines += ["", f"Timing includes periodic checks ({load}). Both point columns "
              "use frozen V3-A opponents with separate deals at each budget.", "",
              f"| 20M opponents | {left} points | {right} points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |",
              "|---|---:|---:|---:|---:|---:|"]
    for opp in OPPONENTS:
        tables = [r["tournaments"][opp] for r in rows]
        a, b = [mean(t[k]["score"]["mean"] for t in tables) for k in keys]
        gap = interval([t[candidate]["paired_points"]["mean"] for t in tables])
        wins = 100*mean(t[candidate]["paired_win_share"]["mean"] for t in tables)
        long_gap = mean(sum(t[candidate]["by_size"][str(n)]["points"] -
                            t[baseline]["by_size"][str(n)]["points"] for n in range(7,11))
                        for t in tables)
        lines.append(f"| {opp} | {a:.2f} | {b:.2f} | {gap} | {wins:+.2f} | {long_gap:+.2f} |")
    lines += outcome_table(rows, dict(zip(keys, labels)))
    flagged = [p for r in rows for p,c in r["checks"].items() if "warning" in c]
    lines += ["", f"Exports requiring additional parity checks: {len(flagged)}.", *flagged]
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    if json.loads((ROOT/"plan.json").read_text()) != plan():
        raise SystemExit("Plan changed")
    if json.loads((ROOT/"exit-codes.json").read_text()) != dict.fromkeys(plan(), 0):
        raise SystemExit("Check training exits")
    OUTPUT.mkdir()
    with ProcessPoolExecutor(max_workers=4) as pool:
        list(pool.map(run, SEEDS))
    reports = [json.loads((OUTPUT / f"{s}.json").read_text()) for s in SEEDS]
    (OUTPUT/"README.md").write_text(summary(reports))
