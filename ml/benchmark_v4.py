"""Short alternating fresh-policy timings for the matched V4 study."""
import json
from pathlib import Path
from benchmark_rollout import measure

if __name__ == "__main__":
    with Path("results/v4-timing.jsonl").open("x") as out:
        for seed, order in [(65, (False, True)), (66, (True, False))]:
            for v4 in order:
                row = measure("fast", seed, batches=5, environments=32, workers=4, suit_policy=v4)
                row.update(v4=v4, workers=4)
                print(json.dumps(row), file=out, flush=True)
                print(seed, v4, round(row["sps"]), flush=True)
