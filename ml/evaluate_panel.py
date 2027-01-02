"""Independent paired tournaments with modern opponents and seat-swapped direct games."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
import json
from pathlib import Path
from statistics import mean

from evaluate import load
from report_panel import summarize
from evaluate_suit_average import SuitAverage
from oh_hell.evaluation import OnnxAgent, add_bids, play_table, round_stats

ORDERS = list(permutations(range(3)))
TABLES = {"V3-A": ("v3a",)*3, "Plain 60M": ("plain",)*3,
          "Averaged 60M": ("avg",)*3, "V4.8": ("v48",)*3,
          "Mixed": ("avg", "v48", "heuristic")}
DIRECT = "Direct"
METRICS = ("points", "opponents", "margin", "win", "exact", "over", "under", "bid", "long")


def frozen(name, report, hashes):
    agent = load(name, hashes)
    if hashes[name] != json.loads(Path(report).read_text())["sha256"][name]:
        raise ValueError(f"Changed checkpoint {name}")
    return agent


def v48(seed):
    folder = "restart" if seed in (55, 56) else "confirm"
    return f"checkpoints/v4-narrow-{folder}/w96/{seed}/model_20000000.onnx"


def original(seed):
    return f"checkpoints/multicore/workers4-{seed}/model_20000000.onnx"


def opponents(hashes, opponent_seed=58):
    def strong(seed):
        return frozen(f"checkpoints/depth60/d3-{seed}/model_60000000.onnx",
                      f"results/suit-average-60m/{seed}.json", hashes)
    return dict(v3a=load("v3a-20m", hashes), plain=strong(63),
                avg=OnnxAgent(SuitAverage(strong(64).policy)),
                v48=frozen(v48(opponent_seed), f"results/v4-narrow-four/{opponent_seed}.json", hashes),
                heuristic=load("heuristic", hashes))


def layout(i):
    # Four possible seats times six arrangements of the other three seats.
    seat = i % 4
    return seat, [seat] + [(seat+1+j) % 4 for j in ORDERS[(i//4) % 6]]


def record(result, seat):
    me = result[seat]
    other = (sum(r.score for r in result)-me.score)/3
    r = round_stats(me.rounds)
    return dict(points=me.score, opponents=other, margin=me.score-other, win=me.win,
                exact=r["exact"], over=r["too_many"], under=r["too_few"], bid=r["bid"],
                long=sum(x[3] for x in me.rounds if x[0] >= 7))


def games(agents, i, seed, panel, bids=None):
    direct = panel == DIRECT
    others = ("B", "avg", "v48") if direct else TABLES[panel]
    seat, order = layout(i)
    pair = {"A": [], "B": []}
    for who in pair:
        labels = [who, *others]
        if direct and who == "B":
            labels[1] = "A"
        seats = [None]*4
        for pos, label in zip(order, labels):
            seats[pos] = label
        results = play_table([agents[k] for k in seats], seed)
        if bids is not None:
            add_bids(bids[who], results[seat].rounds)
            if direct:
                add_bids(bids[labels[1]], results[order[1]].rounds)
        pair[who].append(record(results, seat))
        if direct:
            pair[labels[1]].append(record(results, order[1]))
    return {k: {m: mean(r[m] for r in rows) for m in METRICS} for k, rows in pair.items()}


def run(job):
    index, paths, root, start, count, opponent_seed = job
    hashes = {}
    agents = opponents(hashes, opponent_seed)
    for label, path in zip(("A", "B"), paths):
        agents[label] = load(path, hashes)
    meta = dict(paths=paths, sha256=hashes, start=start, deals=count, opponent_seed=opponent_seed)
    meta["bids"] = {}
    with (root/f"{index}.jsonl").open("x") as out:
        for panel in [*TABLES, DIRECT]:
            bids = meta["bids"][panel] = {"A": {}, "B": {}}
            for i in range(count):
                pair = games(agents, i, start+i, panel, bids)
                print(json.dumps(dict(panel=panel, seed=start+i, **pair)), file=out)
            out.flush()
            print(index, panel, count, flush=True)
    (root/f"{index}.json").write_text(json.dumps(meta, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", nargs=2, action="append", metavar=("CANDIDATE", "CONTROL"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--start", type=int, default=1_310_000)
    parser.add_argument("--deals", type=int, default=480)
    parser.add_argument("--opponent-seed", type=int, choices=(55, 56, 57, 58), default=58)
    args = parser.parse_args()
    if args.deals < 24 or args.deals % 24:
        parser.error("Deal count must be a positive multiple of 24")
    pairs = args.pair or [(v48(s), original(s)) for s in (55, 56)]
    root = args.output
    root.mkdir()
    if not args.pair:
        for s in (55, 56):
            for path in (v48(s), original(s)):
                frozen(path, f"results/v4-narrow-four/{s}.json", {})
    jobs = [(i, pair, root, args.start, args.deals, args.opponent_seed) for i, pair in enumerate(pairs)]
    with ProcessPoolExecutor(max_workers=min(2, len(pairs))) as pool:
        list(pool.map(run, jobs))
    summarize(root)


if __name__ == "__main__":
    main()
