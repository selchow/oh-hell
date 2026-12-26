"""Test a six-way non-trump suit average on frozen plain-three models."""
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
import json
from pathlib import Path
from time import perf_counter

import numpy as np

from evaluate import load
from oh_hell import encoding as enc
from oh_hell.evaluation import OnnxAgent, tournament
from report_metrics import outcome_table

OUTPUT = Path("results/suit-average-60m")
SEEDS = (63, 64)
DEAL = 1_170_000
MATCHES = 1000


def indices():
    # Gather the input for each renamed position. Invert the action mapping
    # so each output column refers to the same card before masking.
    obs, actions = [], []
    for order in permutations((1, 2, 3)):
        suits = np.array((0, *order))
        cards = np.arange(52).reshape(4, 13)[suits].ravel()
        idx = np.arange(enc.VOID_OBS_SIZE)
        for block in (enc.SLICE_MY_HAND, enc.SLICE_TRUMP_CARD, enc.SLICE_PLAYED_CARDS,
                      enc.SLICE_TRICK_LEFT, enc.SLICE_TRICK_ACROSS, enc.SLICE_TRICK_RIGHT,
                      enc.SLICE_BEATS_TRICK, enc.SLICE_BOSS_CARDS):
            idx[block] = block.start + cards
        idx[enc.SLICE_LEAD_SUIT] = enc.SLICE_LEAD_SUIT.start + suits
        idx[enc.OBS_SIZE:] = idx[enc.OBS_SIZE:].reshape(3, 4)[:, suits].ravel()
        obs.append(idx)
        actions.append(np.r_[np.argsort(cards), np.arange(52, enc.ACTION_SPACE_SIZE)])
    return np.stack(obs), np.stack(actions)


OBS, ACTIONS = indices()


class SuitAverage:
    width = enc.VOID_OBS_SIZE

    def __init__(self, policy):
        if policy.width != self.width:
            raise ValueError("Expected a V3-A policy")
        self.session = policy.session

    def probabilities(self, obs, mask):
        raw = self.session.run(["logits"], {"obs": obs[OBS]})[0]
        logits = np.take_along_axis(raw, ACTIONS, axis=1).astype(float)
        logits[:, ~mask] = -np.inf
        p = np.exp(logits - logits.max(axis=1, keepdims=True))
        p /= p.sum(axis=1, keepdims=True)
        return np.sort(p, axis=0).mean(axis=0)

    def act(self, obs, mask, rng):
        p = self.probabilities(obs, mask)
        return int(np.argmax(p))


def run(seed):
    hashes = {}
    name = f"checkpoints/depth60/d3-{seed}/model_60000000.onnx"
    base = load(name, hashes)
    prior = json.loads(Path(f"results/depth60/{seed}.json").read_text())
    if hashes[name] != prior["sha256"][name]:
        raise ValueError("Changed checkpoint")
    averaged = OnnxAgent(SuitAverage(base.policy))
    opp = load("v3a-20m", hashes)
    start = perf_counter()
    table = tournament({"original": base, "averaged": averaged}, opp, MATCHES, DEAL)
    report = dict(training_seed=seed, match_seed=DEAL, matches=MATCHES, sha256=hashes,
                  seconds=perf_counter()-start, tournaments={"v3a-20m": table})
    with (OUTPUT / f"{seed}.json").open("x") as f:
        json.dump(report, f, indent=2)
    return report


if __name__ == "__main__":
    OUTPUT.mkdir()
    with ProcessPoolExecutor(max_workers=2) as pool:
        reports = list(pool.map(run, SEEDS))
    lines = ["# Averaging all six side-suit arrangements at 60M",
             *outcome_table(reports), "", "Paired points on 1,000 shared deals per seed. "
             "Intervals describe deal variation for each frozen model.", ""]
    for r in reports:
        delta = r["tournaments"]["v3a-20m"]["averaged"]["paired_points"]
        lo, hi = delta["ci95"]
        seed = r["training_seed"]
        lines.append(f"- [Seed {seed}]({seed}.json) {delta['mean']:+.3f} [{lo:+.2f}, {hi:+.2f}]")
    text = "\n".join(lines) + "\n"
    (OUTPUT / "README.md").write_text(text)
    print(text)
