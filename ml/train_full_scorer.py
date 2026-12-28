"""Add a second card scoring layer while preserving V4.8's width."""
import json
from pathlib import Path
from time import monotonic, sleep

import train_strategy_depth as strategy
import train_scorer_depth as depth
from depth_followup import run_followup

ROOT = Path("checkpoints/v4-scorer-full")
OUTPUT = Path("results/v4-scorer-full")
LABEL = "d2w256"
CONTROLS = ("d1", "d2")


def plan():
    original = depth.plan()
    if original != json.loads((depth.ROOT/"plan.json").read_text()):
        raise ValueError("Depth plan changed")
    jobs = {}
    for seed in depth.ORDER:
        args = original[f"d1-{seed}"].copy()
        args[args.index("--card-depth")+1] = "2"
        args[args.index("--save-path")+1] = str(ROOT/LABEL/str(seed)/"model.zip")
        jobs[f"{LABEL}-{seed}"] = args
    return jobs


def wait_for_strategy():
    deadline = monotonic() + 16 * 3600
    print("Waiting for strategy training and panels", flush=True)
    while monotonic() < deadline:
        if "Completed strategy panels" in Path("results/strategydepth.log").read_text().splitlines():
            codes = json.loads((strategy.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(strategy.plan(), 0):
                raise ValueError("Incomplete strategy training")
            return
        sleep(60)
    raise TimeoutError("Check results/strategydepth.log and .err")


def main():
    jobs = plan()
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    wait_for_strategy()
    run_followup(jobs, ROOT, OUTPUT, LABEL, CONTROLS,
                 "256×256 scorer versus d1 (256) and d2 (140×140) at 20M")
    print("Completed full scorer panels", flush=True)


if __name__ == "__main__":
    main()
