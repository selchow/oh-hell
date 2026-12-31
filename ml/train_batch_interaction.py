"""Complete the 4/6 epoch by 256/512 minibatch comparison at 20M."""
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
import subprocess
import sys

import train_epochs as epochs
import train_minibatch as batch
from train_architecture import run
from train_lr_start import plan, prior
from evaluate_panel import TABLES
from oh_hell.evaluation import estimate

ROOT = Path("checkpoints/v4-batch-interaction")
OUTPUT = Path("results/v4-batch-interaction")
NEW = "e4b256"
START, DEALS = 1_460_000, 960
PAIRS = {"four": (NEW, "e4b512"), "six": ("e6b256", "e6b512"),
         "baseline": (NEW, "e6b512")}


def jobs():
    return {k: v + ["--epochs", "4"] for k, v in
            plan(ROOT, {NEW: 256}, "--batch-size").items()}


def references(seed):
    return {"e6b512": prior.folder("linear", seed).parent,
            "e4b512": epochs.ROOT/"epochs4", "e6b256": batch.ROOT/"batch256"}


def verify():
    prior.verify()
    for seed in prior.SEEDS:
        config = epochs.trace(prior.folder("linear", seed), 6)[0]["config"]
        for label, source, n, size in (("e4b512", epochs, 4, 512), ("e6b256", batch, 6, 256)):
            folder = references(seed)[label]/str(seed)
            actual = epochs.trace(folder, n, size)[0]["config"]
            expected = dict(config, batch_size=size, n_epochs=n)
            if any(actual.get(k) != v for k, v in expected.items()):
                raise ValueError(f"Changed settings in {folder}")
            report = json.loads((source.OUTPUT/f"{seed}.json").read_text())
            for step in prior.STEPS:
                path = folder/f"model_{step*1_000_000}.onnx"
                if sha256(path.read_bytes()).hexdigest() != report["sha256"][str(path)]:
                    raise ValueError(f"Changed model {path}")


def contrast(panel, count=DEALS, seeds=prior.SEEDS):
    """Within each deal, compare the gain from smaller batches at four vs six epochs."""
    effects = []
    for i in range(len(seeds)):
        deltas = {}
        for name in PAIRS:
            rows = {}
            with (panel/name/f"{i}.jsonl").open() as f:
                for row in map(json.loads, f):
                    if row["panel"] == "Direct":
                        continue
                    key = row["seed"], row["panel"]
                    if key in rows:
                        raise ValueError("Repeated deal")
                    rows[key] = row["A"]["points"] - row["B"]["points"]
            if rows.keys() != {(START+j, table) for j in range(count) for table in TABLES}:
                raise ValueError("Missing or mismatched deals")
            deltas[name] = [mean(rows[START+j, table] for table in TABLES) for j in range(count)]
        deltas["interaction"] = [a-b for a, b in zip(deltas["four"], deltas["six"])]
        effects.append(deltas)
    return {key: dict(by_seed={s: mean(d[key]) for s, d in zip(seeds, effects)},
                      by_deal=estimate([mean(group) for group in zip(*(d[key] for d in effects))]))
            for key in effects[0]}


def panels():
    models = {}
    for seed in prior.SEEDS:
        for label, root in {NEW: ROOT/NEW, **references(seed)}.items():
            models[label, seed] = str(root/str(seed)/"model_20000000.onnx")
    for name, (a, b) in PAIRS.items():
        cmd = [sys.executable, "-u", "evaluate_panel.py", "--output", str(OUTPUT/name),
               "--start", str(START), "--deals", str(DEALS)]
        for seed in prior.SEEDS:
            cmd.extend(["--pair", models[a, seed], models[b, seed]])
        subprocess.run(cmd, check=True)
    (OUTPUT/"contrast.json").write_text(json.dumps(contrast(OUTPUT), indent=2))
    cmd = [sys.executable, "review_panel_bank.py", "--out", str(OUTPUT/"tactics")]
    for (label, seed), path in models.items():
        cmd.extend(["--model", f"{label}-{seed}", path])
    subprocess.run(cmd, check=True)


def main():
    if ROOT.exists() or OUTPUT.exists():
        raise FileExistsError("Choose fresh paths")
    verify()
    recipes = jobs()
    ROOT.mkdir()
    (ROOT/NEW).mkdir()
    OUTPUT.mkdir()
    (ROOT/"plan.json").write_text(json.dumps(recipes, indent=2))
    codes, checks, rows = {}, {}, []
    for seed in prior.SEEDS:
        key = f"{NEW}-{seed}"
        codes[key] = run((key, recipes[key]))
        (ROOT/"exit-codes.json").write_text(json.dumps(codes))
        if codes[key]:
            raise SystemExit(f"Check training log for {key}")
        checks[key] = epochs.check_updates(ROOT/NEW/str(seed), seed, 4, 256)
        (OUTPUT/"update-checks.json").write_text(json.dumps(checks, indent=2))
        report = prior.base.compare(seed, root=ROOT/NEW, variant=NEW, references=references(seed),
                                    mid_seed=prior.MID, final_seed=prior.FINAL)
        (OUTPUT/f"{seed}.json").write_text(json.dumps(report, indent=2))
        rows.append(report)
        (OUTPUT/"README.md").write_text(prior.base.summary(rows, NEW, "V4 epoch and minibatch interaction"))
        print(f"Completed seed {seed}", flush=True)
    panels()
    print("Completed PPO interaction panels", flush=True)


if __name__ == "__main__":
    main()
