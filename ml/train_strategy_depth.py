"""Test whether V4.8 can drop one strategy layer after the scorer queue."""
import json
from pathlib import Path
from time import monotonic, sleep

import train_compact_scorer as compact
import train_scorer_depth as depth
from depth_followup import run_followup

ROOT = Path("checkpoints/v4-strategy-depth")
OUTPUT = Path("results/v4-strategy-depth")
LABEL = "strategy2"


def plan():
    original = depth.plan()
    if original != json.loads((depth.ROOT/"plan.json").read_text()):
        raise ValueError("Depth plan changed")
    jobs = {}
    for seed in depth.ORDER:
        args = original[f"d1-{seed}"].copy()
        args[args.index("--net-depth")+1] = "2"
        args[args.index("--save-path")+1] = str(ROOT/LABEL/str(seed)/"model.zip")
        jobs[f"{LABEL}-{seed}"] = args
    return jobs


def wait_for_compact():
    deadline = monotonic() + 14 * 3600
    print("Waiting for compact training and panels", flush=True)
    while monotonic() < deadline:
        if "Completed compact panels" in Path("results/scorercompact.log").read_text().splitlines():
            codes = json.loads((compact.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(compact.plan(), 0):
                raise ValueError("Incomplete compact training")
            return
        sleep(60)
    raise TimeoutError("Check results/scorercompact.log and .err")


def main():
    jobs = plan()
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    wait_for_compact()
    run_followup(jobs, ROOT, OUTPUT, LABEL, ("d1",), "96-wide strategy depth at 20M (d1 is V4.8)")
    print("Completed strategy panels", flush=True)


if __name__ == "__main__":
    main()
