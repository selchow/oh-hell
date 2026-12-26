"""Matched tournaments with frozen serial controls and fresh deals."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

from evaluate import load
from evaluate_architecture import study
from evaluate_environments import checked_model, elapsed, PRIMARY, summary
from oh_hell.evaluation import tournament
from oh_hell.scenarios import evaluate
from train_opponents import ROOT, OUTPUT, SEEDS, STEPS, plan, verify_control

MID_SEED = 1_090_000
FINAL_SEED = 1_100_000


def run(seed, matches=2000, midpoint=1000, samples=2000):
    import torch
    torch.set_num_threads(1)
    cases = json.loads(Path("scenarios.json").read_text())
    folders = {"serial": verify_control(seed), "batched": ROOT / f"batched-{seed}"}
    times = {key: elapsed(folder/"train.log") for key, folder in folders.items()}
    hashes, checks, history = {}, {}, {}
    for step in STEPS:
        stem = f"model_{step*1_000_000}"
        path = folders["batched"] / f"{stem}.zip"
        model, checks[str(path)] = checked_model(path)
        paths = {"serial": folders["serial"] / f"{stem}.onnx", "batched": model}
        agents = {k: load(str(p), hashes) for k, p in paths.items()}
        history[step] = evaluate(agents, cases, 800000)
        if step == 10:
            mid = tournament(agents, load(PRIMARY, hashes), midpoint, MID_SEED)
    result = study(seed, paths, hashes, cases, matches, samples, FINAL_SEED)
    result.update(seconds=times, milestones=history, checks=checks,
                  midpoint=mid, midpoint_seed=MID_SEED, midpoint_matches=midpoint)
    with (OUTPUT / f"{seed}.json").open("x") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)


def report(rows):
    return summary(rows, keys=("serial", "batched"), labels=("serial", "batched"),
                   title="Batched opponent inference at 32 environments") + (
        "\nSerial times use prior runs with mixed worker loads. "
        "See the [alternating single-trainer benchmark](../opponent-batches.jsonl) "
        "for a controlled speed comparison.\n")


if __name__ == "__main__":
    if json.loads((ROOT/"plan.json").read_text()) != plan():
        raise SystemExit("Plan changed")
    if json.loads((ROOT/"exit-codes.json").read_text()) != dict.fromkeys(plan(), 0):
        raise SystemExit("Check training exits")
    OUTPUT.mkdir()
    with ProcessPoolExecutor(max_workers=4) as pool:
        list(pool.map(run, SEEDS))
    reports = [json.loads((OUTPUT / f"{s}.json").read_text()) for s in SEEDS]
    (OUTPUT/"README.md").write_text(report(reports))
