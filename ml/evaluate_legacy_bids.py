"""Replay the V4 opening-bid validation deals with frozen 384x3 policies."""
import json
import random
from pathlib import Path

import numpy as np

from evaluate_high_bids import play, strength
from evaluate_panel import frozen, v48
from evaluate_suit_average import OBS, SuitAverage
from oh_hell import OhHellRound
from oh_hell.encoding import BID_ACTION_OFFSET, encode_action_mask
from oh_hell.evaluation import perspective


def evaluate():
    hashes, results = {}, {}
    models = {}
    for seed in (63, 64):
        for step in (20, 60):
            path = f"checkpoints/depth60/d3-{seed}/model_{step*1_000_000}.onnx"
            models[f"{seed}-{step}"] = frozen(path, f"results/depth60/{seed}.json", hashes)
    player_hashes = hashes.copy()
    opponent = frozen(v48(58), 'results/v4-narrow-four/58.json', hashes)
    comparisons = {}
    for n in (10, 9, 8):
        start = 1_600_000 + n*20_000
        views = [perspective(OhHellRound(n, rng=random.Random(i))) for i in range(start, start+20_000)]
        counts = np.array([strength(v.hands[1], v.trump_card) for v in views])
        masks = np.stack([encode_action_mask(v) for v in views])
        assert np.all(masks[:, BID_ACTION_OFFSET:BID_ACTION_OFFSET+n+1])
        for name, agent in models.items():
            avg = SuitAverage(agent.policy)
            rows = []
            for i in range(0, len(views), 128):
                obs = np.stack([agent.observation(v) for v in views[i:i+128]])
                batch = obs[:, OBS].reshape(-1, avg.width)
                raw = avg.session.run(["logits"], {"obs": batch})[0]
                # Bid indices stay fixed under suit permutations. Only bids are legal.
                logits = raw[:, BID_ACTION_OFFSET:BID_ACTION_OFFSET+n+1].astype(float)
                p = np.exp(logits-logits.max(axis=1, keepdims=True))
                rows.append((p/p.sum(axis=1, keepdims=True)).reshape(len(obs), 6, n+1))
            p = np.concatenate(rows)
            for label, probs in (("plain", p[:, 0]), ("averaged", np.sort(p, axis=1).mean(axis=1))):
                bids = probs.argmax(axis=1)
                for j in (0, 1, 127, 128, 19999, int(counts.argmax())):
                    v = views[j]
                    ref = agent.choose(v, None) if label == "plain" else avg.act(agent.observation(v), masks[j], None)-BID_ACTION_OFFSET
                    assert ref == bids[j]
                key = f"{name}-{label}-{n}"
                results[key] = dict(counts=np.bincount(bids, minlength=n+1).tolist(),
                                    strong=np.bincount(bids[counts >= 5], minlength=n+1).tolist(),
                                    mean_four_plus=float(probs[:, 4:].sum(axis=1).mean()))
                if label == "plain":
                    pairs = []
                    for j in np.flatnonzero(counts >= 6):
                        seed = start + int(j)
                        rnd = OhHellRound(n, rng=random.Random(seed))
                        bid = int(bids[j])
                        assert bid == agent.choose(perspective(rnd), None)
                        pairs.append([seed, bid, *[play(rnd.hands, rnd.trump_card, b, agent, opponent)
                                                  for b in (bid, 5)]])
                    comparisons[key] = pairs
    with Path("results/legacy-bid-five.json").open("x") as f:
        json.dump(dict(sha256=hashes, pairs=comparisons), f)
    with Path("results/legacy-opening-bids.json").open("x") as f:
        json.dump(dict(sha256=player_hashes, results=results), f, indent=2)


if __name__ == "__main__":
    evaluate()
