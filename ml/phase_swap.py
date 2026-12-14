"""Paired 2 × 2 experiment with frozen bidding and play policies."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from evaluate import load
from oh_hell import Phase
from oh_hell.evaluation import Agent, estimate, play, round_stats

LINEUPS = {"A": ("v2", "v2"), "B": ("v2", "v3a"),
           "C": ("v3a", "v2"), "D": ("v3a", "v3a")}
# In A, B, C, D order. Positive means a gain from switching to V3-A.
CONTRASTS = {
    "bid_with_v2_play": (-1, 0, 1, 0),
    "bid_with_v3a_play": (0, -1, 0, 1),
    "play_with_v2_bid": (-1, 1, 0, 0),
    "play_with_v3a_bid": (0, 0, -1, 1),
    "mean_bid_effect": (-.5, -.5, .5, .5),
    "mean_play_effect": (-.5, .5, -.5, .5),
    "interaction": (1, -1, -1, 1),
    "both": (-1, 0, 0, 1),
}


@dataclass
class SplitAgent:
    bidder: Agent
    player: Agent

    def choose(self, view, rng):
        agent = self.bidder if view.phase == Phase.BIDDING else self.player
        return agent.choose(view, rng)


def run_block(task):
    opponent, seed, start, stop, expected_hashes = task
    hashes = {}
    models = {key: load(key, hashes) for key in ("v2", "v3a", "heuristic")}
    if hashes != expected_hashes:
        raise ValueError("Model changed during evaluation")
    agents = [SplitAgent(models[b], models[p]) for b, p in LINEUPS.values()]
    return [tuple(play(agent, models[opponent], seed + i, i % 4) for agent in agents)
            for i in range(start, stop)]


def summarize(matches):
    lineups = {}
    for key, results in zip(LINEUPS, zip(*matches)):
        rows = [row for result in results for row in result.rounds]
        lineups[key] = dict(score=estimate([r.score for r in results]),
                            win_share=estimate([r.win for r in results]),
                            rounds=round_stats(rows))
    effects = {}
    for name, weights in CONTRASTS.items():
        effects[name] = {
            metric: estimate([sum(w * getattr(r, metric) for w, r in zip(weights, match))
                              for match in matches])
            for metric in ("score", "win")
        }
    differences = {"higher": [], "lower": [], "same": []}
    for match in matches:
        for a, b, c, d in zip(*(r.rounds for r in match)):
            if a[1] != b[1] or c[1] != d[1]:
                raise ValueError("Play policy affected bidding")
            if a[1] == c[1] and (a != c or b != d):
                raise ValueError("Identical bids and play policies diverged")
            group = "higher" if c[1] > a[1] else "lower" if c[1] < a[1] else "same"
            differences[group].append((a, b, c, d))
    groups = {key: {k: round_stats(rows) for k, rows in zip(LINEUPS, zip(*subset))}
              for key, subset in differences.items()}
    return dict(lineups=lineups, paired=effects, v3a_bid_relative_to_v2=groups)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=920000)
    parser.add_argument("--matches", type=int, default=4000)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.matches < 2 or args.workers < 1 or args.output.exists():
        parser.error("Need >=2 matches, >=1 worker and an unused output path")
    hashes = {}
    for key in ("v2", "v3a"):
        load(key, hashes)
    report = dict(seed=args.seed, matches=args.matches, sha256=hashes,
                  bidder_player=LINEUPS, weights=CONTRASTS, opponents={})
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for opponent in ("heuristic", "v2"):
            tasks = [(opponent, args.seed, i, min(i + 250, args.matches), hashes)
                     for i in range(0, args.matches, 250)]
            matches = []
            for block in pool.map(run_block, tasks):
                matches.extend(block)
                print(opponent, len(matches), flush=True)
            report["opponents"][opponent] = summarize(matches)
    with args.output.open("x") as out:
        json.dump(report, out, indent=2)
        out.write("\n")


if __name__ == "__main__":
    main()
