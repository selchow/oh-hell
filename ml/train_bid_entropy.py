"""Two matched V4 screens. Keep play entropy and all control settings fixed."""
import json
from math import isclose
from pathlib import Path

from train_epochs import check_updates
from train_lr_start import plan, run_study

SEEDS = (55, 56)
STUDIES = (
    ("early", {"bid04": .04, "bid08": .08}, 10_000_000),
    ("long", {"bid02": .02, "bid04": .04, "bid08": .08}, 20_000_000),
)


def paths(name):
    return Path(f"checkpoints/v4-bid-{name}"), Path(f"results/v4-bid-{name}")


def jobs(name, variants, decay):
    root, _ = paths(name)
    return {key: args + ["--bid-decay-steps", str(decay)]
            for key, args in plan(root, variants, "--bid-initial-entropy").items()
            if int(key.split("-")[-1]) in SEEDS}


def verify(name, variants, decay, label, seed):
    folder = paths(name)[0]/label/str(seed)
    info = check_updates(folder, seed, 6, 512)
    with (folder/"model.diagnostics.jsonl").open() as f:
        for row in map(json.loads, f):
            target = .005 + (variants[label]-.005)*max(0., 1-row["step"]/decay)
            if not isclose(row["bid_entropy_coefficient"], target, rel_tol=1e-10):
                raise ValueError(f"Wrong bidding coefficient at {row['step']}")
            for size, stats in row["bid"]["by_size"].items():
                for key in ("sampled_counts", "greedy_counts"):
                    if sum(stats[key]) != stats["decisions"] or len(stats[key]) != int(size)+1:
                        raise ValueError(f"Bad bid counts at {row['step']}")
    return dict(info, bid_start=variants[label], bid_decay=decay)


def study(name, variants, decay):
    root, output = paths(name)
    def check(label, seed):
        return verify(name, variants, decay, label, seed)
    run_study(jobs(name, variants, decay), tuple(variants), root, output, check,
              "bid-checks.json", f"V4 bid entropy decay over {decay//1_000_000}M steps",
              2_010_000, f"Completed {name} bidding panels", seeds=SEEDS)


if __name__ == "__main__":
    for config in STUDIES:
        study(*config)
