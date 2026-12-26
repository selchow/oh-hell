"""Paired endgame simulation screen for frozen suit-averaged 60M players."""
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
import os
from pathlib import Path
from time import perf_counter

from evaluate import load
from evaluate_suit_average import SuitAverage
from oh_hell.evaluation import OnnxAgent, tournament
from oh_hell.lookahead import Lookahead
from report_metrics import outcome_table


DEAL, MATCHES = 1_270_000, 400


def run(seed, samples, root, max_cards):
    os.nice(10)
    hashes = {}
    name = f"checkpoints/depth60/d3-{seed}/model_60000000.onnx"
    base = load(name, hashes)
    opp = load("v3a-20m", hashes)
    if hashes != json.loads(Path(f"results/suit-average-60m/{seed}.json").read_text())["sha256"]:
        raise ValueError("Changed frozen policies")
    avg = OnnxAgent(SuitAverage(base.policy))
    search = Lookahead(avg, opp, samples=samples, max_cards=max_cards)
    start = perf_counter()
    table = tournament({"averaged": avg, "simulation": search, "original": base}, opp, MATCHES, DEAL)
    report = dict(training_seed=seed, match_seed=DEAL, matches=MATCHES, sha256=hashes,
                  seconds=perf_counter()-start, samples=search.samples, max_cards=search.max_cards,
                  searches=search.searches, changes=search.changes, search_seconds=search.seconds,
                  tournaments={"v3a-20m": table})
    with (root / f"{seed}.json").open("x") as out:
        json.dump(report, out, indent=2)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=16)
    parser.add_argument("--max-cards", type=int, choices=range(2, 11), default=3)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("samples must be positive")
    suffix = "" if args.max_cards == 3 else f"-cards{args.max_cards}"
    ROOT = Path(f"results/lookahead-{args.samples}{suffix}")
    ROOT.mkdir(exist_ok=True)
    if any(ROOT.iterdir()):
        raise FileExistsError(ROOT)
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(run, (63, 64), [args.samples]*2, [ROOT]*2, [args.max_cards]*2))
    lines = ["# Card lookahead at 60M", "",
             "400 shared deals against three frozen V3-A opponents. Simulation uses the averaged "
             f"player with {args.samples} legal hidden deals per choice with up to {args.max_cards} cards remaining.",
             *outcome_table(rows), "", "Changes vs averaging alone, with approximate 95% intervals "
             "over deals per fixed model. Both models use the same deals.", ""]
    for row in rows:
        seed = row["training_seed"]
        delta = row["tournaments"]["v3a-20m"]["simulation"]["paired_points"]
        lo, hi = delta["ci95"]
        lines.append(f"- [Seed {seed}]({seed}.json) {delta['mean']:+.2f} points [{lo:+.2f}, {hi:+.2f}], "
                     f"{row['changes']} changes in {row['searches']} searches.")
    result = "\n".join(lines)+"\n"
    (ROOT/"README.md").write_text(result)
    print(result)
