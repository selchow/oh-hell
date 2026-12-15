"""Search recorded decisions for better moves under a frozen continuation policy."""
import copy
import random
from functools import lru_cache
from math import comb

from oh_hell import OhHellMatch, Phase, card_to_str, full_deck, suit_of
from oh_hell.evaluation import estimate, perspective
from oh_hell.scenarios import replay


def collect(agent, count, seed):
    """Record replayable histories without consulting subsequent actions or scores."""
    rng = random.Random(seed)
    rows = []
    game = 0
    while len(rows) < count:
        match = OhHellMatch(rng=random.Random(f"{seed}/match/{game}"))
        while not match.is_over:
            rnd = match.current_round
            hands = [[card_to_str(c, False) for c in h] for h in rnd.hands]
            bids, plays = [], []
            while rnd.phase != Phase.ROUND_OVER:
                choice = agent.choose(perspective(rnd), rng)
                if rnd.phase == Phase.BIDDING:
                    bids.append(choice)
                    rnd.place_bid(choice)
                    continue
                seat = rnd.current_player
                if 2 <= len(rnd.hands[seat]) <= 4 and len(rnd.legal_cards()) > 1:
                    rows.append(dict(id=len(rows), game=game, dealer=rnd.dealer,
                                     hands=hands, bids=bids, plays=plays.copy(),
                                     trump=card_to_str(rnd.trump_card, False)))
                    if len(rows) == count:
                        return rows
                plays.append(card_to_str(choice, False))
                rnd.play_card(choice)
            match.advance_round()
        game += 1
    return rows


def sampler(view):
    """Uniform legal remaining hands, including the possibility of undealt cards.

    Failure to follow suit rules that suit out. Leading unbroken trump rules
    every other suit out. For a legal history these are all constraints on
    remaining cards. Weight each next suit by the number of completions.
    """
    seat = view.current_player
    forbidden = [set() for _ in range(4)]
    broken = False
    known = {view.trump_card, *view.hands[seat]}
    for plays in [t.plays for t in view.completed_tricks] + [view.current_trick]:
        if not plays:
            continue
        leader, first = plays[0]
        lead = suit_of(first)
        if view.config.must_break_trump and not broken and lead == view.trump_suit:
            forbidden[leader].update(set(range(4)) - {lead})
        for player, card in plays:
            known.add(card)
            suit = suit_of(card)
            if suit != lead:
                forbidden[player].add(lead)
            broken |= suit == view.trump_suit

    pools = [[] for _ in range(4)]
    for c in full_deck():
        if c not in known:
            pools[suit_of(c)].append(c)
    played = {p for p, _ in view.current_trick}
    remaining = view.hand_size - len(view.completed_tricks)
    slots = [p for p in range(4) if p != seat for _ in range(remaining - (p in played))]
    slots.sort(key=lambda p: -len(forbidden[p]))
    counts = tuple(map(len, pools))

    @lru_cache(None)
    def options(i, sizes):
        if i == len(slots):
            return 1, ()
        total, choices = 0, []
        for suit, size in enumerate(sizes):
            if not size or suit in forbidden[slots[i]]:
                continue
            after = sizes[:suit] + (size - 1,) + sizes[suit + 1:]
            ways, _ = options(i + 1, after)
            if ways:
                total += size * ways
                choices.append((total, suit, after))
        return total, choices

    if not options(0, counts)[0]:
        raise ValueError("No legal hidden hands")

    def draw(rng):
        cards = [pool.copy() for pool in pools]
        hands = [[] for _ in range(4)]
        hands[seat] = view.hands[seat].copy()
        sizes = counts
        for i, p in enumerate(slots):
            total, choices = options(i, sizes)
            pick = rng.randrange(total)
            for limit, suit, after in choices:
                if pick < limit:
                    hands[p].append(cards[suit].pop(rng.randrange(sizes[suit])))
                    sizes = after
                    break
        for hand in hands:
            hand.sort()
        return hands
    return draw


def finish(view, hands, card, agent, rng):
    """Force one card, then play to the exact-bid outcome."""
    rnd = copy.copy(view)
    rnd.hands = [h.copy() for h in hands]
    for key in ("tricks_won", "current_trick", "played_cards", "completed_tricks"):
        setattr(rnd, key, getattr(view, key).copy())
    seat = rnd.current_player
    bid = rnd.bids[seat]
    while True:
        rnd.play_card(card)
        needed = bid - rnd.tricks_won[seat]
        left = rnd.hand_size - len(rnd.completed_tricks)
        if not 0 <= needed <= left:
            return 0
        if not left:
            return 1
        legal = rnd.legal_cards()
        card = legal[0] if len(legal) == 1 else agent.choose(perspective(rnd), rng)


def compare(case, agent, continuation, samples, seed, challenger=None):
    view = perspective(replay(case))
    seat = view.current_player
    weights = agent.probabilities(view)
    preferred = agent.choose(view, random.Random(seed))
    draw = sampler(view)
    rng = random.Random(seed)
    scores = {c: [] for c in weights}
    for i in range(samples):
        hands = draw(rng)
        for card in scores:
            # ONNX policies are deterministic. Only the hidden deal varies.
            scores[card].append(finish(view, hands, card, continuation, rng))
    if challenger is None:
        challenger = max((c for c in scores if c != preferred), key=lambda c: sum(scores[c]))
    if challenger == preferred or challenger not in scores:
        raise ValueError("Invalid nominated alternative")
    delta = [a - b for a, b in zip(scores[challenger], scores[preferred])]
    gain = estimate([d * (10 + view.bids[seat]) for d in delta])
    return dict(id=case["id"], preferred=preferred, challenger=challenger,
                weights=weights, exact={c: sum(v)/samples for c, v in scores.items()},
                gain=gain, wins=delta.count(1), losses=delta.count(-1))


def paired_p(row):
    """One-sided exact sign test on discordant paired outcomes."""
    n = row["wins"] + row["losses"]
    return sum(comb(n, k) for k in range(row["wins"], n+1)) / (1 << n)
