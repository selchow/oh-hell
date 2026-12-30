"""Replay the six-epoch controls and taper the entropy bonus during 10M–20M."""
import json
from math import isclose
from pathlib import Path
from time import monotonic, sleep

import train_epochs as epochs
from train_lr_start import BUDGET, plan, prior, run_study

ROOT = Path("checkpoints/v4-entropy-taper")
OUTPUT = Path("results/v4-entropy-taper")
VARIANTS = {"taper": 0.0}


def check_taper(label, seed):
    return check_pair(seed, ROOT/label/str(seed), prior.folder("linear", seed))


def check_pair(seed, folder, baseline):
    state = prior.state_equal(folder/"model_10000000.zip", baseline/"model_10000000.zip")
    if not all(state.values()):
        raise ValueError(f"10M policy or optimizer mismatch for {seed}")
    rows = epochs.trace(folder, 6)
    for row, ref in zip(rows, epochs.trace(baseline, 6), strict=True):
        step = row["step"]
        expected = ref["entropy_coefficient"] * min(1., max(0., 2 - 2*step/BUDGET))
        if (step != ref["step"] or row["learning_rate"] != ref["learning_rate"]
                or not isclose(row["entropy_coefficient"], expected, abs_tol=1e-14)):
            raise ValueError(f"Schedule mismatch for {seed} at {step}")
    return dict(midpoint=state, samples=len(rows), final_entropy=rows[-1]["entropy_coefficient"])


def wait_for_epochs():
    log = Path("results/epochs.log")
    deadline = monotonic() + 12*3600
    while "Completed PPO epoch panels" not in log.read_text().splitlines():
        if monotonic() >= deadline or "Traceback" in Path("results/epochs.err").read_text():
            raise RuntimeError("Epoch study failed or timed out")
        sleep(30)
    codes = json.loads((epochs.ROOT/"exit-codes.json").read_text())
    if codes != dict.fromkeys(plan(epochs.ROOT, epochs.EPOCHS, "--epochs"), 0):
        raise RuntimeError("Incomplete epoch runs")


if __name__ == "__main__":
    print("Waiting for PPO epoch panels", flush=True)
    wait_for_epochs()
    run_study(plan(ROOT, VARIANTS, "--final-entropy"), tuple(VARIANTS), ROOT, OUTPUT,
              check_taper, "taper-checks.json", "V4 entropy taper vs fixed 0.005 after 10M",
              1_410_000, "Completed entropy taper panel")
