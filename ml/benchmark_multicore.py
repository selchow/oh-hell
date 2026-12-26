"""Compare synchronous worker counts with the serial 32-game trainer."""
import argparse
import json
from pathlib import Path
from time import perf_counter
from zipfile import ZipFile

import torch

from benchmark_rollout import measure


def preload(model, callback):
    """Fill all 20 slots with frozen plain-three policies. Start from the last weights."""
    for steps in (2, 5, 10, 15, 20):
        for seed in range(55, 59):
            path = Path(f"checkpoints/env-count/env32-{seed}/model_{steps}000000.zip")
            with ZipFile(path) as archive, archive.open("policy.pth") as source:
                model.policy.load_state_dict(torch.load(source, map_location="cpu", weights_only=True))
            callback.pool.add_snapshot(model)
            if callback.publish_snapshot:
                callback.publish_snapshot(callback.pool.snapshots[-1], len(callback.pool.snapshots))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--full", type=int, help="Compare this worker count with serial on a full pool")
    args = parser.parse_args()
    counts = [0, args.full] if args.full else [0, 1, 2, 4, 6, 8]
    with args.output.open("x") as out:
        for seed, order in [(61, counts), (62, reversed(counts))]:
            for workers in order:
                start = perf_counter()
                row = measure("fast", seed, batches=12 if args.full else 4, environments=32,
                              workers=workers, preload=preload if args.full else None)
                row.update(full_pool=bool(args.full), workers=workers, wall_seconds=perf_counter()-start)
                print(json.dumps(row), file=out, flush=True)
                print(seed, workers, round(row["sps"]), flush=True)
