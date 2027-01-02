"""Compare frozen card players with identical targets and native bids."""
import copy
import json
import random
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

from evaluate_high_bids import Higher, strength
from evaluate_panel import frozen, original, v48
from oh_hell import OhHellMatch, Phase
from oh_hell.evaluation import perspective
from train_lr_tail import folder

OUT = Path('results/shared-bids')
START = 2_050_000
N = 3200


@lru_cache(None)
def load_models(seed, legacy):
    hashes = {}
    report = f'results/v4-gae/{seed}.json'
    players = [
        frozen(original(seed), report, hashes),
        frozen(str(folder('linear', seed)/'model_20000000.onnx'), report, hashes),
        frozen(f'checkpoints/depth60/d3-{legacy}/model_60000000.onnx',
               f'results/depth60/{legacy}.json', hashes)]
    opp = frozen(v48(58), 'results/v4-narrow-four/58.json', hashes)
    return players, opp, hashes


def finish(rnd, seat, bid, agent, opp):
    r = copy.deepcopy(rnd)
    r.place_bid(bid)
    while r.phase == Phase.BIDDING:
        r.place_bid(opp.choose(perspective(r), None))
    while r.phase == Phase.PLAYING:
        legal = r.legal_cards()
        who = agent if r.current_player == seat else opp
        r.play_card(legal[0] if len(legal) == 1 else who.choose(perspective(r), None))
    return r


def game(i):
    seed, legacy, seat, bidder = 55+i//4%4, 63+i//16%2, i%4, i//32%2
    players, opp, _ = load_models(seed, legacy)
    match = OhHellMatch(rng=random.Random(START+i))
    totals = [[0]*4 for _ in range(6)]
    rounds = []
    while not match.is_over:
        rnd = match.current_round
        while rnd.current_player != seat:
            rnd.place_bid(opp.choose(perspective(rnd), None))
        view = perspective(rnd)
        native = [p.choose(view, None) for p in players]
        target = Higher(players[bidder]).choose(view, None)
        outcomes = [finish(rnd, seat, target, p, opp) for p in players]
        assert all(x.bids == outcomes[0].bids for x in outcomes)
        outcomes += [outcomes[j] if b == target else finish(rnd, seat, b, players[j], opp)
                     for j, b in enumerate(native)]
        for total, result in zip(totals, outcomes):
            for j, value in enumerate(result.round_scores):
                total[j] += value
        rounds.append([target, *native, *[r.tricks_won[seat] for r in outcomes]])
        match.current_round = outcomes[0]
        match.advance_round()
    wins = [float(t[seat] == max(t))/t.count(max(t)) for t in totals]
    return [START+i, seed, legacy, seat, bidder, rounds, wins]


def openings():
    import numpy as np
    from oh_hell import OhHellRound
    from oh_hell.encoding import BID_ACTION_OFFSET
    views = [perspective(OhHellRound(10, rng=random.Random(i))) for i in range(1_500_000, 1_502_000)]
    strong = np.array([strength(v.hands[1], v.trump_card) >= 5 for v in views])
    tables = {}
    hashes = {}
    for seed in range(55, 59):
        for step in [2, 5, 10, 15, 20]:
            for key, root in [('v3', Path(original(seed)).parent), ('v4', folder('linear', seed)),
                              ('wide', Path('checkpoints/v4-suits')/str(seed))]:
                agent = frozen(str(root/f'model_{step*1000000}.onnx'), f'results/v4-gae/{seed}.json', hashes)
                obs = np.stack([agent.observation(v) for v in views])
                logits = agent.policy.session.run(['logits'], {'obs': obs})[0][:, BID_ACTION_OFFSET:]
                p = np.exp(logits-logits.max(axis=1, keepdims=True))
                p /= p.sum(axis=1, keepdims=True)
                bids = p.argmax(axis=1)
                assert all(bids[i] == agent.choose(views[i], None) for i in (0, 37, 1999))
                tables[f'{key}-{seed}-{step}'] = dict(counts=np.bincount(bids, minlength=11).tolist(),
                    strong_four=float(p[strong, 4].mean()), confidence=float(p.max(axis=1).mean()))
    with (OUT/'bid-traces.json').open('x') as f:
        json.dump(dict(sha256=hashes, tables=tables), f, indent=2)


def summarize():
    import numpy as np
    with (OUT/'games.jsonl').open() as f:
        rows = list(map(json.loads, f))
    assert [r[0] for r in rows] == list(range(START, START+N))
    data = np.array([r[5] for r in rows])
    bids = data[:, :, [0, 0, 0, 1, 2, 3]]
    made = bids == data[:, :, 4:]
    pts = made * (10+bids)
    wins = np.array([r[6] for r in rows])
    def stats(x):
        def effect(d):
            return [float(d.mean()), float(1.96*d.std(ddof=1)/np.sqrt(len(d)))]
        return dict(means=x.mean(axis=0).tolist(), vs20=effect(x[:, 1]-x[:, 0]),
                    vs60=effect(x[:, 1]-x[:, 2]), native20=effect(x[:, 4]-x[:, 3]),
                    native60=effect(x[:, 4]-x[:, 5]))
    result = dict(points=stats(pts.sum(axis=1)), exact=stats(made.mean(axis=1)), win=stats(wins),
                  long=stats(pts[:, :4].sum(axis=1)))
    for field, index in [('bidder', 4), ('seed', 1)]:
        for key in sorted({r[index] for r in rows}):
            result[f'{field}-{key}'] = stats(pts[[r[index] == key for r in rows]].sum(axis=1))
    for bid in range(6):
        mask = bids[:, :, 0] == bid
        result[f'bid-{bid}'] = [int(mask.sum()), *made[mask][:, :3].mean(axis=0).tolist()]
    with (OUT/'summary.json').open('x') as f:
        json.dump(result, f, indent=2)


if __name__ == '__main__':
    OUT.mkdir()
    with ProcessPoolExecutor(4) as pool, (OUT/'games.jsonl').open('x') as out:
        for row in pool.map(game, range(N), chunksize=8):
            print(json.dumps(row, separators=(',', ':')), file=out)
    openings()
    summarize()
