"""Summarize the four prespecified seed pairs after evaluate_counts.py."""
from pathlib import Path
import hashlib
import json
from statistics import mean, stdev

from train_counts import SEEDS

ROOT = Path("results/v3b")


def interval(values):
    assert len(values) == 4
    m = mean(values)
    half = 3.18245 * stdev(values) / 2  # two-sided t, df=3
    return f"{m:+.3f} [{m-half:+.2f}, {m+half:+.2f}]"


def main():
    reports = [json.loads((ROOT / f"{s}.json").read_text()) for s in SEEDS]
    for seed, r in zip(SEEDS, reports):
        assert r["training_seed"] == seed and r["match_seed"] == 990000 and r["matches"] == 1000
        for path, expected in r["sha256"].items():
            if path.endswith(".onnx"):
                assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == expected
    lines = ["# V3-B · Higher and lower card counts", "",
             "[Protocol](../../EVALUATION.md#v3-b-higher-and-lower-card-counts) · " +
             " · ".join(f"[Seed {s}]({s}.json)" for s in SEEDS), "",
             "Each pair shares an annealed entropy schedule, a 20M training budget and two 384-unit hidden layers. V3-B adds 104 inputs, changing initialization and adding 79,872 weights. Scores use the same 1,000 deals for all models. Intervals use four paired training-seed differences with three degrees of freedom, conditional on these deals. Treat the small sample cautiously.", "",
             "## Match points", "",
             "| Three opponents | V3-A | V3-B | V3-B masked | V3-B minus V3-A [95%] | V3-B minus masked [95%] |",
             "|---|---:|---:|---:|---:|---:|"]
    keys = ["control", "counts", "masked"]
    for opp in ("v3a-20m", "v2", "heuristic"):
        tables = [r["tournaments"][opp] for r in reports]
        scores = [[t[k]["score"]["mean"] for t in tables] for k in keys]
        a,b,m = scores
        lines.append(f"| {opp} | {mean(a):.2f} | {mean(b):.2f} | {mean(m):.2f} | "
                     f"{interval([y-x for x,y in zip(a,b)])} | {interval([x-y for x,y in zip(b,m)])} |")
    lines += ["", "## Win shares", "", "| Three opponents | V3-A | V3-B | V3-B masked |", "|---|---:|---:|---:|"]
    for opp in ("v3a-20m", "v2", "heuristic"):
        shares = [mean(r["tournaments"][opp][k]["win_share"]["mean"] for r in reports) for k in keys]
        lines.append(f"| {opp} | {shares[0]:.2%} | {shares[1]:.2%} | {shares[2]:.2%} |")
    lines += ["", "Masked means only the 104 extra inputs were set to zero at inference. This tests sensitivity to removing a trained input under an unusual observation. The matched control tests whether adding it improves learning.", "",
              "## Paired results by seed", "",
              "| Seed | Δ vs V3-A bots | Δ vs V2 bots | Δ vs heuristic bots | 7♥ puzzle | Ace puzzle | Optimal openings / 2,652 |",
              "|---|---:|---:|---:|---|---|---|"]
    for r in reports:
        diff = " | ".join(f"{r['tournaments'][o]['counts']['paired_points']['mean']:+.3f}"
                          for o in ("v3a-20m","v2","heuristic"))
        a,b = [r["scenarios"][k] for k in keys[:2]]
        moves = " | ".join(f"{a['cases'][i]['choice']} → {b['cases'][i]['choice']}" for i in (-1,-2))
        lines.append(f"| {r['training_seed']} | {diff} | {moves} | {a['opening_bids']['optimal']} → {b['opening_bids']['optimal']} |")
    lines += ["", "Choices and opening-bid counts are V3-A → V3-B. Deltas are match points. For each seed, the opponent labeled V3-A is always the frozen published V3-A 20M policy.", "",
              "## Saved decisions", "",
              "The stored 60M model continues after the first action. Positive changes favor V3-B. The 24 selected hands have unusually large effects and are exploratory. The nominated alternative is the challenger to the original 60M choice.", "",
              "| Seed | Points gained per decision on bank | Nominated choices / 24 |", "|---|---:|---:|"]
    gaps = []
    for r in reports:
        a,b = [r["bank"][k]["other_minus_reference_per_decision"]["mean"] for k in keys[:2]]
        picks = [sum(x["nominated"] for x in r["probes"][k]["finalists"].values()) for k in keys[:2]]
        gaps.append(b-a)
        lines.append(f"| {r['training_seed']} | {b-a:+.4f} | {picks[0]} → {picks[1]} |")
    lines += ["", "Mean bank change with 95% interval over seeds " + interval(gaps), "",
              "## V3-B puzzle choices over training", "",
              "| Seed | 2M | 5M | 10M | 15M | 20M |", "|---|---|---|---|---|---|"]
    for r in reports:
        moves = " | ".join(f"{s['cases'][-1]['choice']} / {s['cases'][-2]['choice']}" for s in r["milestones"].values())
        lines.append(f"| {r['training_seed']} | {moves} |")
    lines += ["", "Middle trump / ace discard. Only the 20M milestones entered the full tournaments.", ""]
    (ROOT / "README.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
