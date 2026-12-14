"""Evaluate frozen policies without installing the PyTorch training stack."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from oh_hell.baselines import HeuristicPolicy, RandomPolicy
from oh_hell.evaluation import OnnxAgent, OnnxPolicy, V2Agent, tournament

ROOT = Path(__file__).resolve().parent
V2 = ROOT.parent / "web/public/models/oh_hell_v2.onnx"


def load(name, hashes):
    if name == "heuristic":
        return V2Agent(HeuristicPolicy())
    if name == "random":
        return V2Agent(RandomPolicy())
    frozen = {
        "v2": (V2, "9e66d0fc554e2cf34960e29eb7329cc1d2e47ee352529b6a30133885d09486c0"),
        "v3a": (V2.with_name("oh_hell_v3a.onnx"), "21275828f2d2a93c0eb03317f4af38cf4fdc1b3865d8dd1df1cefd3cc5a09b46"),
        "v3a-20m": (V2.with_name("oh_hell_v3a_20m.onnx"), "2021debe964f2a7e4b44eda4c3a20eeff2a4ef2d23fb8b849d8c5e2a25e76c03"),
    }
    blind = name in ("v3a-blind", "v3a-20m-blind")
    key = name.removesuffix("-blind") if blind else name
    path, expected = frozen.get(key, (Path(name), None))
    hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    if expected and hashes[name] != expected:
        raise ValueError(f"Frozen {key} changed. Use a new filename for the candidate.")
    return OnnxAgent(OnnxPolicy(path), hide_voids=blind)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["tournament", "scenarios"])
    parser.add_argument("--agents", nargs="+", default=["heuristic", "v2"])
    parser.add_argument("--opponents", nargs="+", default=["heuristic", "v2"])
    parser.add_argument("--matches", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=410000)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--samples", type=int, default=0)
    args = parser.parse_args()
    hashes = {}
    agents = {name: load(name, hashes) for name in args.agents}
    report = dict(seed=args.seed, sha256=hashes)
    if args.mode == "tournament":
        report.update(matches=args.matches, reference=args.agents[0], tournaments={})
        for name in args.opponents:
            opponent = load(name, hashes)
            table = tournament(agents, opponent, args.matches, args.seed)
            report["tournaments"][name] = table
            for key, row in table.items():
                print(f"{key} vs 3 x {name}: {row['score']['mean']:.2f} points, "
                      f"{row['win_share']['mean']:.2%} wins, "
                      f"{row['rounds']['exact']:.2%} exact", flush=True)
    else:
        from oh_hell.scenarios import evaluate, replay, rollouts
        cases = json.loads((ROOT / "scenarios.json").read_text())
        report["scenarios"] = evaluate(agents, cases, args.seed)
        if args.samples:
            report["samples"] = args.samples
            report["rollouts"] = {
                case["name"]: {
                    name: rollouts(replay(case), agent, args.samples, args.seed)
                    for name, agent in agents.items()
                } for case in cases if case.get("simulate")
            }
    output = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(output + "\n")
    else:
        print(output)


if __name__ == "__main__":
    main()
