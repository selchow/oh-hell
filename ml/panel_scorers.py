"""Post-process the current card scorer study without modifying its live controller."""
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic, sleep

import train_v4_scorer as study
from evaluate_panel import frozen, v48

ROOT = Path("results/panel-scorers")
WIDTHS = (128,384,512)


def wait_for_study():
    deadline = monotonic() + 12*3600
    while monotonic() < deadline:
        if "Completed seed 56" in Path("results/v4scorer.log").read_text().splitlines():
            codes = json.loads((study.ROOT/"exit-codes.json").read_text())
            if codes != dict.fromkeys(study.plan(), 0):
                raise ValueError("Incomplete scorer study")
            return
        sleep(60)
    raise TimeoutError("Check the scorer training log")


def commands():
    models = []
    for width in WIDTHS:
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(ROOT/f"card{width}")]
        for seed in study.GROUPS:
            path = str(study.ROOT/f"card{width}"/str(seed)/"model_20000000.onnx")
            cmd.extend(["--pair", path, v48(seed)])
            models.extend(["--model", f"card{width}-{seed}", path])
        yield cmd
    for seed in study.GROUPS:
        models.extend(["--model", f"card256-{seed}", v48(seed)])
    yield [sys.executable, "review_panel_bank.py", "--out", str(ROOT/"tactics"), *models]


if __name__ == "__main__":
    if ROOT.exists():
        raise FileExistsError(ROOT)
    print("Waiting for both scorer evaluations", flush=True)
    wait_for_study()
    for seed in study.GROUPS:
        study.verify(seed)
        for width in WIDTHS:
            path = str(study.ROOT/f"card{width}"/str(seed)/"model_20000000.onnx")
            frozen(path, study.OUTPUT/f"{seed}.json", {})
    ROOT.mkdir()
    for cmd in commands():
        print("Running", cmd[:5], flush=True)
        subprocess.run(cmd, check=True)
    print("Completed scorer panels", flush=True)
