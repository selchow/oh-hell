"""Cross frozen bidders and players against three V4.8 opponents on common deals."""
import json
import random
from collections import Counter
from statistics import mean
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from evaluate_panel import frozen, layout, v48
from oh_hell import OhHellRound, Phase
from oh_hell.evaluation import perspective, play_table
from train_lr_tail import folder

OUT = Path('results/v4-seed56')
START = 1_490_000


class Split:
    def __init__(self, bidder, player):
        self.bidder = bidder
        self.player = player

    def choose(self, view, rng):
        return (self.bidder if view.phase == Phase.BIDDING else self.player).choose(view, rng)


def load_models(seed, step):
    hashes = {}
    opponent = frozen(v48(58), 'results/v4-narrow-four/58.json', hashes)
    models = {}
    for label, study in [('linear', 'gae'), ('gae90', 'gae'), ('cap1', 'grad-cap')]:
        root = folder(label, seed) if label == 'linear' else Path(f'checkpoints/v4-{study}/{label}/{seed}')
        models[label] = frozen(str(root/f'model_{step*1_000_000}.onnx'),
                               f'results/v4-{study}/{seed}.json', hashes)
    return models, opponent, hashes


def bid_probe():
    # Fix the bidder first to act so no earlier bids can influence this probe.
    views = [perspective(OhHellRound(10, rng=random.Random(i))) for i in range(1_500_000, 1_502_000)]
    report = {}
    for seed in range(55, 59):
        for step in ((2, 5, 10, 15, 20) if seed == 56 else (20,)):
            models, _, _ = load_models(seed, step)
            for label, model in models.items():
                probs = [model.probabilities(v) for v in views]
                assert all(3 in p and 4 in p for p in probs)
                report[f'{seed}-{step}-{label}'] = dict(
                    greedy=Counter(max(p, key=p.get) for p in probs),
                    mean_three=mean(p[3] for p in probs),
                    max_three=max(p[3] for p in probs),
                    mean_four_plus=mean(sum(v for k, v in p.items() if k >= 4) for p in probs))
    with (OUT/'bids.json').open('x') as f:
        json.dump(report, f, indent=2)


def run(job):
    seed, step, count = job
    models, opponent, hashes = load_models(seed, step)
    rows = {}
    for b in models:
        for p in models:
            if b != p and 'linear' not in (b, p):
                continue
            games = []
            for i in range(count):
                seat, _ = layout(i)
                table = [opponent]*4
                table[seat] = Split(models[b], models[p])
                result = play_table(table, START+i)[seat]
                games.append([result.win, *[[bid, tricks, points] for _, bid, tricks, points
                                            in sorted(result.rounds)]])
            rows[b+'/'+p] = games
    with (OUT/f'{seed}-{step}.json').open('x') as f:
        json.dump(dict(seed=seed, millions=step, start=START, sha256=hashes, games=rows), f,
                  separators=(',', ':'))
    print('Finished', job, flush=True)


def summarize():
    import math
    from statistics import stdev

    def delta(xs, ys):
        diffs = [x-y for x, y in zip(xs, ys, strict=True)]
        return [mean(diffs), 1.96*stdev(diffs)/math.sqrt(len(diffs))]

    summary = {}
    for path in sorted(OUT.glob('??-*.json')):
        data = json.loads(path.read_text())
        games = data['games']
        scores = {key: [sum(r[2] for r in g[1:]) for g in rows] for key, rows in games.items()}
        ref = 'linear/linear'
        info = {}
        for key, rows in games.items():
            b, p = key.split('/')
            assert len(rows) == (960 if path.stem == '56-20' else 240)
            assert all(len(g) == 11 for g in rows)
            assert all([r[0] for r in g[1:]] == [r[0] for r in h[1:]]
                       for g, h in zip(rows, games[b+'/'+b], strict=True))
            info[key] = dict(points=mean(scores[key]), win=mean(g[0] for g in rows),
                             exact=mean(r[0] == r[1] for g in rows for r in g[1:]),
                             vs_control=delta(scores[key], scores[ref]),
                             bidder_gain=delta(scores[key], scores[p+'/'+p]),
                             by_size=[mean(g[n][2] for g in rows) for n in range(1, 11)])
            if b == 'linear':
                info[key]['gain_on_threes'] = mean(
                    sum(x[2]-y[2] for x, y in zip(g[1:], h[1:]) if x[0] == 3)
                    for g, h in zip(rows, games[p+'/'+p], strict=True))
        summary[path.stem] = info
    return summary


if __name__ == '__main__':
    OUT.mkdir()
    jobs = [(56, n, 240) for n in (2, 5, 10, 15)] + [
        (s, 20, 960 if s == 56 else 240) for s in range(55, 59)]
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(run, jobs))
    bid_probe()
    with (OUT/'summary.json').open('x') as f:
        json.dump(summarize(), f, indent=2)
