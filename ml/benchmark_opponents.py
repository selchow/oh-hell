"""Alternate serial and batched snapshot inference at 32 environments."""
import json
from pathlib import Path
import sys

from benchmark_rollout import measure


if __name__ == "__main__":
    with Path(sys.argv[1]).open("x") as out:
        for seed, modes in [(59, ("fast", "batched")), (60, ("batched", "fast"))]:
            for mode in modes:
                row = measure(mode, seed, batches=10, environments=32)
                print(json.dumps(row), file=out, flush=True)
                print(seed, mode, round(row["sps"]), flush=True)
