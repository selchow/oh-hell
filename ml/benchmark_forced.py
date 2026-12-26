"""Compare the production forced-move shortcut and fixed-size PPO rollouts."""
import json
from pathlib import Path
import sys

from benchmark_rollout import measure


def main(path):
    cases = [("base", 8), ("fast", 8), ("fast", 16), ("fast", 32), ("fast", 64)]
    with path.open("x") as out:
        for seed, order in [(53, cases), (54, reversed(cases))]:
            hashes = set()
            for mode, n in order:
                result = measure(mode, seed, batches=8 if n == 8 else 4, environments=n)
                print(json.dumps(result), file=out, flush=True)
                print(seed, mode, n, round(result["sps"]), result["sha256"][:10], flush=True)
                if n == 8:
                    hashes.add(result["sha256"])
            if len(hashes) != 1:
                raise RuntimeError(f"Policy mismatch for seed {seed}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
