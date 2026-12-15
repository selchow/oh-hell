"""Mine non-forced endgame decisions and confirm nominated alternatives."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

from discovery_report import render
from evaluate import load
from oh_hell.discovery import collect, compare, paired_p


def setup(model, continuation, cases):
    global policy, follow, bank
    policy = load(model, {})
    follow = policy if model == continuation else load(continuation, {})
    bank = cases


def run(task):
    index, samples, seed, challenger = task
    return compare(bank[index], policy, follow, samples, seed, challenger)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, help="Frozen ONNX agent name or file")
    parser.add_argument("--continuation", help="Frozen ONNX agent for all subsequent plays")
    parser.add_argument("--bank", type=Path, help="Reuse a previous bank.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--positions", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=970000)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--samples", type=int, nargs=3, default=[32, 256, 2000])
    parser.add_argument("--shortlist", type=int, default=200)
    parser.add_argument("--finalists", type=int, default=24)
    args = parser.parse_args()
    if min(args.samples) < 2 or min(args.workers, args.positions, args.shortlist, args.finalists) < 1:
        parser.error("Need positive counts and at least two deals per stage")
    hashes = {}
    model = load(args.model, hashes)
    continuation = args.continuation or args.model
    for agent in (model, load(continuation, hashes)):
        if not hasattr(agent, "probabilities"):
            parser.error("Both policies must be frozen ONNX agents")
    out = args.output
    out.mkdir(parents=True, exist_ok=False)

    def save(name, data):
        (out / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False) + "\n")

    if args.bank:
        corpus = json.loads(args.bank.read_text())
    else:
        corpus = dict(source=args.model, sha256=hashes[args.model], seed=args.seed,
                      cases=collect(model, args.positions, args.seed))
    cases = corpus["cases"]
    if not cases or any(c["id"] != i for i, c in enumerate(cases)):
        parser.error("Bank must have contiguous IDs from zero")
    save("bank", corpus)
    save("protocol", dict(vars(args), bank=str(args.bank) if args.bank else None,
                          output=str(out), continuation=continuation, sha256=hashes))
    print("Bank", len(cases), flush=True)
    candidates = [(i, None) for i in range(len(cases))]
    with ProcessPoolExecutor(max_workers=args.workers, initializer=setup,
                             initargs=(args.model, continuation, cases)) as pool:
        for stage, samples in zip(("screen", "refine", "confirm"), args.samples):
            tasks = [(i, samples, f"{args.seed}/{stage}/{i}", card) for i, card in candidates]
            results = []
            for row in pool.map(run, tasks, chunksize=max(1, 256 // samples)):
                results.append(row)
                if len(results) % 1000 == 0:
                    print(stage, len(results), flush=True)
            results.sort(key=lambda r: -r["gain"]["mean"])
            if stage == "confirm":
                for r in results:
                    r["adjusted_p"] = min(1, paired_p(r) * len(results))
                    r["confirmed"] = r["adjusted_p"] <= .05
            save(stage, results)
            print(stage, len(results), "done", flush=True)
            if stage == "screen":
                candidates = [(r["id"], None) for r in results[:args.shortlist]]
            elif stage == "refine":
                candidates = [(r["id"], r["challenger"]) for r in results[:args.finalists]]

    render(out)


if __name__ == "__main__":
    main()
