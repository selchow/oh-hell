"""Paired opening bids, with unseen cards sampled before any opponent action."""
import json
import random
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

from evaluate_panel import frozen, v48
from oh_hell import OhHellRound, Phase
from oh_hell.evaluation import perspective
from train_lr_tail import folder

OUT = Path('results/v4-high-bids')


def strength(hand, up):
    return sum(c//13 == up//13 or c%13 == 12 for c in hand)


@lru_cache(None)
def agents(seed, rival):
    hashes = {}
    player = frozen(str(folder('linear', seed)/'model_20000000.onnx'),
                    f'results/v4-gae/{seed}.json', hashes)
    opponent = frozen(v48(58), 'results/v4-narrow-four/58.json', hashes) if rival == 'v48' else frozen(
        'checkpoints/depth60/d3-63/model_60000000.onnx', 'results/suit-average-60m/63.json', hashes)
    return player, opponent, hashes


def sample(hand, up, rng):
    deck = [c for c in range(52) if c not in hand and c != up]
    rng.shuffle(deck)
    n = len(hand)
    return [deck[:n], hand, deck[n:2*n], deck[2*n:3*n]]


def play(hands, up, bid, player, opponent):
    rnd = OhHellRound.from_deal(hands, up)
    rnd.place_bid(bid)
    while rnd.phase != Phase.ROUND_OVER:
        agent = player if rnd.current_player == 1 else opponent
        if rnd.phase == Phase.BIDDING:
            rnd.place_bid(agent.choose(perspective(rnd), None))
        else:
            legal = rnd.legal_cards()
            rnd.play_card(legal[0] if len(legal) == 1 else agent.choose(perspective(rnd), None))
    return rnd.tricks_won[1]


def probe(job):
    n, bucket, index = job
    player, opp, _ = agents(56, 'v48')
    rng = random.Random(f'opening-screen-{n}-{bucket}-{index}')
    while True:
        cards = rng.sample(range(52), n+1)
        hand, up = sorted(cards[:-1]), cards[-1]
        if min(6, strength(hand, up)) == bucket:
            break
    draws = [sample(hand, up, rng) for _ in range(16)]
    view = perspective(OhHellRound.from_deal(draws[0], up))
    preferred = player.choose(view, None)
    return dict(hand=hand, up=up, preferred=preferred, bucket=bucket, index=index,
                tricks={b: [play(d, up, b, player, opp) for d in draws]
                        for b in sorted({preferred, 2, 3, 4, 5})})


def screen():
    OUT.mkdir()
    jobs = [(n, b, i) for n in (8, 9, 10) for b in (4, 5, 6) for i in range(60)]
    with ProcessPoolExecutor(5) as pool, (OUT/'screen.jsonl').open('x') as f:
        for row in pool.map(probe, jobs):
            print(json.dumps(row), file=f, flush=True)


def validate_block(job):
    n, block = job
    rows = []
    bids = [0]*(n+1)
    for i in range(block*500, (block+1)*500):
        deal = 1_600_000 + n*20_000 + i
        rnd = OhHellRound(n, rng=random.Random(deal))
        seed = 55+i%4
        player, _, _ = agents(seed, 'v48')
        bid = player.choose(perspective(rnd), None)
        bids[bid] += 1
        count = strength(rnd.hands[1], rnd.trump_card)
        if count < 5:
            continue
        target = min(5, count-1)
        outcomes = {}
        for rival in ('v48', 'plain'):
            _, opp, _ = agents(seed, rival)
            outcomes[rival] = [play(rnd.hands, rnd.trump_card, k, player, opp) for k in (bid, target)]
        rows.append([deal, seed, count, bid, target, outcomes])
    return dict(n=n, block=block, bids=bids, rows=rows)


def validate():
    jobs = [(n, i) for n in (8, 9, 10) for i in range(40)]
    with ProcessPoolExecutor(5) as pool, (OUT/'validation.jsonl').open('x') as f:
        for row in pool.map(validate_block, jobs):
            print(json.dumps(row), file=f, flush=True)


def example(bucket):
    player, opp, _ = agents(56, 'v48')
    with (OUT/'screen.jsonl').open() as f:
        row = next(r for r in map(json.loads, f)
                   if len(r['hand']) == 10 and r['bucket'] == bucket and not r['index'])
    hand, up = row['hand'], row['up']
    rng = random.Random(f'opening-example-{bucket}')
    draws = [sample(hand, up, rng) for _ in range(1000)]
    row['tricks'] = {b: [play(d, up, b, player, opp) for d in draws] for b in range(2, 6)}
    return row


def examples():
    with ProcessPoolExecutor(3) as pool, (OUT/'examples.json').open('x') as f:
        json.dump(list(pool.map(example, (4, 5, 6))), f)


def summarize():
    from statistics import mean, stdev
    from math import sqrt
    from oh_hell.engine import score_bid

    with (OUT/'validation.jsonl').open() as f:
        data = list(map(json.loads, f))
    assert [(d['n'], d['block']) for d in data] == [(n, i) for n in (8, 9, 10) for i in range(40)]
    assert all(sum(d['bids']) == 500 for d in data)
    report = {}
    for rival in ('v48', 'plain'):
        result = {}
        variance = 0
        for n in (8, 9, 10, None):
            rows = [r for d in data if not n or n == d['n'] for r in d['rows']]
            assert len({r[0] for r in rows}) == len(rows)
            for label, subset in [('all', rows), ('five', [r for r in rows if r[2] == 5]),
                                  ('six_plus', [r for r in rows if r[2] >= 6])]:
                pairs = [[score_bid(r[3+i], r[5][rival][i]) for i in range(2)] for r in subset]
                delta = [b-a for a, b in pairs]
                if n and label == 'all':
                    variance += stdev(delta+[0]*(20000-len(delta)))**2/20000
                result[f'{n or "total"}-{label}'] = dict(
                    count=len(pairs), points=[mean(col) for col in zip(*pairs)],
                    made=[mean(v > 0 for v in col) for col in zip(*pairs)],
                    gain=mean(delta), half95=1.96*stdev(delta)/sqrt(len(delta)),
                    contribution=sum(delta)/20000)
        result['sum_half95'] = 1.96*sqrt(variance)
        report[rival] = result
    return report


class Higher:
    def __init__(self, player):
        self.player = player

    def choose(self, view, rng):
        if view.phase == Phase.BIDDING and view.hand_size >= 8:
            count = strength(view.hands[view.current_player], view.trump_card)
            if count >= 5:
                return min(5, count-1)
        return self.player.choose(view, rng)


def match_block(block):
    from oh_hell.evaluation import play_table
    rows = []
    for i in range(block*100, block*100+100):
        seed = 1_900_000+i
        seat = i%4
        player, opponent, _ = agents(55+(i//4)%4, 'v48')
        # Replicate the match dealer draw and first three deals. Without a trigger
        # the policies are identical, so the paired differences are exactly zero.
        rng = random.Random(seed)
        dealer = rng.randrange(4)
        hits = []
        for n in (10, 9, 8):
            rnd = OhHellRound(n, dealer, rng=rng)
            if strength(rnd.hands[seat], rnd.trump_card) >= 5:
                hits.append([n, (seat-dealer-1)%4])
            dealer = (dealer+1)%4
        if not hits:
            continue
        pair = []
        for agent in (player, Higher(player)):
            table = [opponent]*4
            table[seat] = agent
            r = play_table(table, seed)[seat]
            pair.append([r.score, r.win, sum(b == t for _, b, t, _ in r.rounds),
                         [b for _, b, _, _ in r.rounds[:3]]])
        assert {10-j for j in range(3) if pair[0][3][j] != pair[1][3][j]} == {n for n, _ in hits}
        rows.append([seed, hits, *pair])
    return rows


def matches():
    with ProcessPoolExecutor(5) as pool, (OUT/'matches.jsonl').open('x') as f:
        for rows in pool.map(match_block, range(80)):
            for row in rows:
                print(json.dumps(row), file=f)


def report():
    from math import sqrt
    from statistics import mean, stdev
    results = summarize()
    with (OUT/'matches.jsonl').open() as f:
        rows = list(map(json.loads, f))
    assert len({r[0] for r in rows}) == len(rows)
    results['changed'] = len(rows)
    results['matches'] = {}
    for i, metric in enumerate(('points', 'win_share', 'exact')):
        delta = [(b[i]-a[i])/(10 if i == 2 else 1) for _, _, a, b in rows]
        delta.extend([0]*(8000-len(rows)))
        results['matches'][metric] = [mean(delta), 1.96*stdev(delta)/sqrt(len(delta))]
    results['sha256'] = {}
    for seed in range(55, 59):
        for rival in ('plain', 'v48'):
            results['sha256'].update(agents(seed, rival)[2])
    with (OUT/'summary.json').open('x') as f:
        json.dump(results, f, indent=2)


if __name__ == '__main__':
    screen()
    validate()
    examples()
    matches()
    report()
