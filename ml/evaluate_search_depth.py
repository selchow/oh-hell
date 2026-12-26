"""Compare lookahead depths on paired matches, preserving each completed match."""
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
import json
import os
from pathlib import Path
from time import perf_counter

from evaluate import load
from evaluate_suit_average import SuitAverage
from oh_hell.evaluation import OnnxAgent, estimate, play, round_stats
from oh_hell.lookahead import Lookahead
from report_metrics import outcome_table

ROOT = Path("results/search-depth-64")
DEAL, MATCHES = 1_290_000, 400
DEPTHS = (3, 5, 10)


def run(seed):
    hashes = {}
    base = load(f"checkpoints/depth60/d3-{seed}/model_60000000.onnx", hashes)
    opponent = load("v3a-20m", hashes)
    if hashes != json.loads(Path(f"results/lookahead-64/{seed}.json").read_text())["sha256"]:
        raise ValueError("Changed frozen policies")
    avg = OnnxAgent(SuitAverage(base.policy))
    agents = {"averaged": avg}
    agents.update({f"cards{n}": Lookahead(avg, opponent, samples=64, max_cards=n) for n in DEPTHS})
    table = {}
    results = {}
    with (ROOT / f"{seed}.jsonl").open("x") as raw:
        for name, agent in agents.items():
            start = perf_counter()
            rows = results[name] = []
            for i in range(MATCHES):
                r = play(agent, opponent, DEAL+i, i % 4)
                if name != "averaged" and [x[1] for x in r.rounds] != [x[1] for x in results["averaged"][i].rounds]:
                    raise ValueError("Bids changed")
                rows.append(r)
                print(json.dumps(dict(model=name, deal=DEAL+i, seat=i % 4, **asdict(r))), file=raw, flush=True)
                if i == 0 or (i+1) % 25 == 0:
                    print(seed, name, i+1, round(perf_counter()-start, 2), flush=True)
            rounds = [x for r in rows for x in r.rounds]
            table[name] = dict(seconds=perf_counter()-start, score=estimate([r.score for r in rows]),
                               win_share=estimate([r.win for r in rows]), rounds=round_stats(rounds),
                               by_size={n: round_stats([x for x in rounds if x[0] == n]) for n in range(1, 11)},
                               searches=getattr(agent, "searches", 0), changes=getattr(agent, "changes", 0))
    report = dict(training_seed=seed, sha256=hashes, match_seed=DEAL, matches=MATCHES,
                  samples=64, tournaments={"v3a-20m": table})
    with (ROOT / f"{seed}.json").open("x") as out:
        json.dump(report, out, indent=2)
    return report, results


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    os.nice(10)
    ROOT.mkdir()
    with ProcessPoolExecutor(max_workers=2) as pool:
        reports, results = zip(*pool.map(run, (63, 64)))
    lines = ["# Search depth with 64 samples", *outcome_table(reports), "",
             "Paired differences with approximate 95% intervals across 400 deals, averaging the two fixed models within each deal.", ""]
    for name, ref in (("cards3", "averaged"), ("cards5", "averaged"), ("cards10", "averaged"),
                      ("cards5", "cards3"), ("cards10", "cards5"), ("cards10", "cards3")):
        lines.append(f"### {name} versus {ref}")
        for field, scale, unit in (("score", 1, "points"), ("win", 100, "percentage points of win share")):
            delta = estimate([scale * sum(getattr(t[name][i], field) - getattr(t[ref][i], field)
                                          for t in results) / len(results) for i in range(MATCHES)])
            lo, hi = delta["ci95"]
            lines.append(f"- {delta['mean']:+.2f} {unit} [{lo:+.2f}, {hi:+.2f}]")
        lines.append("")
    (ROOT / "README.md").write_text("\n".join(lines))
