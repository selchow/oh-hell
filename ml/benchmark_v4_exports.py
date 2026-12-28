"""Batch-one inference including masking, with and without observation encoding."""
import json
from pathlib import Path
import random
from statistics import median
from time import perf_counter_ns

import onnxruntime
from evaluate_suit_average import SuitAverage
from oh_hell.evaluation import OnnxAgent, OnnxPolicy, encode_action_mask, perspective
from oh_hell.scenarios import replay

MODELS = {
    "plain": "depth60/d3-63/model_60000000.onnx",
    "averaged": "depth60/d3-63/model_60000000.onnx",
    "baseline": "v4-scorer-depth/d1/55/model_20000000.onnx",
    "strategy2": "v4-strategy-depth/strategy2/55/model_20000000.onnx",
    "full": "v4-scorer-full/d2w256/55/model_20000000.onnx",
    "combined": "v4-strategy-confirm/combined/55/model_20000000.onnx",
}


def benchmark(models=MODELS):
    views = [perspective(replay(case)) for case in json.loads(Path("scenarios.json").read_text())[-2:]]
    rng = random.Random(42)
    tasks, rows = [], {}
    for name, filename in models.items():
        path = Path("checkpoints")/filename
        policy = OnnxPolicy(path)
        agent = OnnxAgent(SuitAverage(policy) if name == "averaged" else policy)
        inputs = [(agent.observation(v), encode_action_mask(v)) for v in views]
        rows[name] = dict(path=str(path), bytes=path.stat().st_size, act=[], choose=[])
        for mode in ("act", "choose"):
            tasks.append((name, agent, inputs, mode))
    count = 1000
    for trial in range(10):
        rng.shuffle(tasks)
        for name, agent, inputs, mode in tasks:
            start = perf_counter_ns()
            if mode == "act":
                for i in range(count):
                    obs, mask = inputs[i % 2]
                    agent.policy.act(obs, mask, rng)
            else:
                for i in range(count):
                    agent.choose(views[i % 2], rng)
            us = (perf_counter_ns()-start)/count/1000
            if trial:
                rows[name][mode].append(us)
    for name, row in rows.items():
        print(name, row["bytes"], *(round(median(row[m]), 2) for m in ("act", "choose")))
    return dict(onnxruntime=onnxruntime.__version__, calls_per_trial=count, microseconds=rows)


if __name__ == "__main__":
    data = benchmark()
    with Path("results/v4-strategy-confirm/inference.json").open("x") as out:
        json.dump(data, out, indent=2)
