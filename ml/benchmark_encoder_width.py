"""Compare single moves and batched forward passes on the same CPU."""
import json
from pathlib import Path
import random
from statistics import median
from time import perf_counter_ns

import numpy as np
from benchmark_v4_exports import benchmark, OnnxAgent, OnnxPolicy, perspective, replay
from train_encoder_boundary import folder, prior

MODELS = {"plain": "multicore/workers4-55", "e64": str(prior.screen.BASELINE.relative_to("checkpoints")/"55")}
for label in ("e32", "e16", "e12", "e8"):
    MODELS[label] = str(folder(label, 55).relative_to("checkpoints")/"55")


def batch_timings(rows):
    rng = random.Random(17)
    agent = OnnxAgent(OnnxPolicy(rows["plain"]["path"]))
    inputs = np.stack([agent.observation(perspective(replay(case)))
                       for case in json.loads(Path("scenarios.json").read_text())[-2:]])
    tasks = []
    for row in rows.values():
        session = OnnxPolicy(row["path"]).session
        for size in (1, 64, 256):
            times = row[f"forward_{size}"] = []
            tasks.append((session, {"obs": np.tile(inputs, (size, 1))[:size].copy()}, size, times))
    for trial in range(10):
        rng.shuffle(tasks)
        for session, feed, size, times in tasks:
            n = {1: 1000, 64: 100, 256: 30}[size]
            start = perf_counter_ns()
            for _ in range(n):
                session.run(["logits"], feed)
            us = (perf_counter_ns()-start)/n/size/1000
            if trial:
                times.append(us)


if __name__ == "__main__":
    data = benchmark({k: f"{d}/model_20000000.onnx" for k, d in MODELS.items()})
    rows = data["microseconds"]
    batch_timings(rows)
    for name, row in rows.items():
        print(name, {k: round(median(v), 3) for k, v in row.items() if isinstance(v, list)})
    with Path("results/encoder-inference-20261228.json").open("x") as f:
        json.dump(data, f, indent=2)
