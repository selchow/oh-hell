"""V4.2: widen only the suit embeddings relative to V4.1."""
from hashlib import sha256
import json
from pathlib import Path

import train_card_width as prior

ROOT = Path("checkpoints/v4-suit128")
OUTPUT = Path("results/v4-suit128")
MID, FINAL = 1_230_000, 1_240_000
LABEL = "suit128"
REFERENCES = {prior.LABEL: prior.ROOT}


def plan():
    jobs = prior.plan()
    for seed, args in jobs.items():
        args[args.index("--save-path")+1] = str(ROOT / seed / "model.zip")
        args.extend(["--suit-width", "128"])
    return jobs


def verify(seed):
    prior.verify(seed)
    record = json.loads((prior.OUTPUT / f"{seed}.json").read_text())
    for step in prior.base.STEPS:
        path = prior.ROOT / str(seed) / f"model_{step * 1_000_000}.onnx"
        if sha256(path.read_bytes()).hexdigest() != record["sha256"][str(path)]:
            raise ValueError(f"Changed V4.1 control {path}")


def main():
    if prior.plan() != json.loads((prior.ROOT / "plan.json").read_text()):
        raise ValueError("V4.1 training plan changed")
    for seed in prior.base.SEEDS:
        verify(seed)
    prior.run_study(plan(), ROOT, OUTPUT, verify, MID, FINAL, LABEL,
                    "V4.2 suit encoder width at 20M", REFERENCES)


if __name__ == "__main__":
    main()
