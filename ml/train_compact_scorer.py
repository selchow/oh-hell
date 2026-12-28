"""Compare a smaller two-layer scorer with the matched depth study."""
import json
from pathlib import Path
from time import monotonic, sleep

import train_scorer_depth as depth
from depth_followup import run_followup

ROOT = Path("checkpoints/v4-scorer-compact")
OUTPUT = Path("results/v4-scorer-compact")
LABEL = "d2w96"
CONTROLS = ("d1", "d2")


def plan():
    original = depth.plan()
    if original != json.loads((depth.ROOT/"plan.json").read_text()):
        raise ValueError("Depth plan changed")
    jobs = {}
    for seed in depth.ORDER:
        args = original[f"d2-{seed}"].copy()
        args[args.index("--card-width")+1] = "96"
        args[args.index("--save-path")+1] = str(ROOT/LABEL/str(seed)/"model.zip")
        jobs[f"{LABEL}-{seed}"] = args
    return jobs


def wait_for_depth():
    deadline = monotonic() + 12 * 3600
    print("Waiting for depth training and panels", flush=True)
    while monotonic() < deadline:
        if "Completed depth panels" in Path("results/scorerdepth.log").read_text().splitlines():
            codes = json.loads((depth.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(depth.plan(), 0):
                raise ValueError("Incomplete depth training")
            return
        sleep(60)
    raise TimeoutError("Check results/scorerdepth.log and .err")


def main():
    jobs = plan()
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    wait_for_depth()
    run_followup(jobs, ROOT, OUTPUT, LABEL, CONTROLS, "Two-layer scorer width at 20M")
    print("Completed compact panels", flush=True)


if __name__ == "__main__":
    main()
