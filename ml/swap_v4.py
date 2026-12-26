"""Cross the V4 and plain 20M bidders and players on the original V3-A evaluation deals."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from statistics import mean

from evaluate import load
from oh_hell.evaluation import play
from phase_swap import SplitAgent, summarize
from report_counts import interval

OUTPUT = Path("results/v4-swap")
SEEDS = (55, 56, 57, 58)
LABELS = {"A": "Original / Original", "B": "Original / V4", "C": "V4 / Original", "D": "V4 / V4"}


def run(seed):
    prior = json.loads(Path(f"results/v4-suits/{seed}.json").read_text())
    hashes = {}
    a = load(f"checkpoints/multicore/workers4-{seed}/model_20000000.onnx", hashes)
    b = load(f"checkpoints/v4-suits/{seed}/model_20000000.onnx", hashes)
    opp = load("v3a-20m", hashes)
    if any(prior["sha256"][path] != digest for path, digest in hashes.items()):
        raise ValueError("Changed model")
    deal, n = prior["match_seed"], prior["matches"]
    assert (deal, n) == (1_190_000, 2000)
    agents = [SplitAgent(bidder, player) for bidder in (a, b) for player in (a, b)]
    games = [tuple(play(agent, opp, deal+i, i%4) for agent in agents) for i in range(n)]
    report = summarize(games)
    for key, model in (("A","original"), ("D","v4")):
        for field, result in report["lineups"][key].items():
            assert result == prior["tournaments"]["v3a-20m"][model][field]
    report["v4_bid_relative_to_original"] = report.pop("v3a_bid_relative_to_v2")
    report["paired"] = {k.replace("v2","original").replace("v3a","v4"): v
                        for k, v in report["paired"].items()}
    report.update(training_seed=seed, matches=n, match_seed=deal, labels=LABELS, sha256=hashes)
    for i, key in enumerate(LABELS):
        report["lineups"][key]["long_points"] = mean(
            sum(row[3] for row in match[i].rounds if row[0]>=7) for match in games)
    with (OUTPUT/f"{seed}.json").open("x") as f:
        json.dump(report, f, indent=2)
    print("Verified", seed, flush=True)
    return report


def summary(rows):
    lines = ["# Original and V4 phase swap at 20M", "",
             " · ".join(f"[Seed {s}]({s}.json)" for s in SEEDS), "",
             "All four pairs replay the same 2,000 V3-A matches per lineup. "
             "Both unchanged policies reproduced the prior tournament results.", "",
             "| Bidder / player | Points | Win share | Bid accuracy | Points 7–10 |",
             "|---|---:|---:|---:|---:|"]
    for k, label in LABELS.items():
        tables = [r["lineups"][k] for r in rows]
        lines.append(f"| {label} | {mean(t['score']['mean'] for t in tables):.3f} | "
                     f"{mean(t['win_share']['mean'] for t in tables):.2%} | "
                     f"{mean(t['rounds']['exact'] for t in tables):.2%} | "
                     f"{mean(t['long_points'] for t in tables):.3f} |")
    lines += ["", "Effects of switching to V4, with approximate 95% intervals over four seeds "
              "conditional on the deals. Each mean effect averages both settings of the other phase.", "",
              "| Switch | Δ points | Δ win share (pp) |", "|---|---:|---:|"]
    for k in rows[0]["paired"]:
        pts = interval([r["paired"][k]["score"]["mean"] for r in rows])
        win = interval([100*r["paired"][k]["win"]["mean"] for r in rows])
        lines.append(f"| {k.replace('_',' ')} | {pts} | {win} |")
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    OUTPUT.mkdir()
    with ProcessPoolExecutor(max_workers=4) as pool:
        reports = list(pool.map(run, SEEDS))
    text = summary(reports)
    (OUTPUT/"README.md").write_text(text)
    print(text)
