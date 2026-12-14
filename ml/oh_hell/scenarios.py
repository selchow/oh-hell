"""Replay public decisions and solve the opening bid of the one-card round."""
from __future__ import annotations

import random
from math import comb

from oh_hell import OhHellRound, Phase, card_to_str, full_deck, parse_card, rank_of, suit_of
from oh_hell.evaluation import perspective


def replay(case):
    hands = [list(map(parse_card, hand)) for hand in case["hands"]]
    rnd = OhHellRound.from_deal(hands, parse_card(case["trump"]), case["dealer"])
    for bid in case["bids"]:
        rnd.place_bid(bid)
    for card in case["plays"]:
        rnd.play_card(parse_card(card))
    return rnd


def lead_win_probability(card, flip):
    # Every opponent is forced to play their sole card. Count cards beating us.
    higher = 12 - rank_of(card)
    if suit_of(card) == suit_of(flip):
        threats = higher - int(rank_of(flip) > rank_of(card))
    else:
        threats = higher + 12
    return comb(50 - threats, 3) / comb(50, 3)


def opening_bids(agent, seed):
    """All equally likely (own card, face-up card) pairs before any public bid."""
    correct = 0
    loss = 0.0
    errors = []
    rng = random.Random(seed)
    for flip in full_deck():
        for card in full_deck():
            if card == flip:
                continue
            others = [c for c in full_deck() if c not in (flip, card)]
            rnd = OhHellRound.from_deal([[card], *[[c] for c in others[:3]]], flip, 3)
            bid = agent.choose(perspective(rnd), rng)
            rnd.place_bid(bid)
            p = lead_win_probability(card, flip)
            points = (10 * (1 - p), 11 * p)
            gap = max(points) - points[bid]
            loss += gap
            if gap == 0:
                correct += 1
            elif len(errors) < 5:
                errors.append(dict(hand=card_to_str(card), flip=card_to_str(flip),
                                   bid=bid, win_probability=p, lost_points=gap))
    total = 52 * 51
    return dict(total=total, optimal=correct, mean_points_lost=loss / total, examples=errors)


def evaluate(agents, cases, seed):
    report = {}
    for name, agent in agents.items():
        rows = []
        for case in cases:
            rnd = replay(case)
            view = perspective(rnd)
            action = agent.choose(view, random.Random(seed))
            if rnd.phase == Phase.BIDDING:
                rnd.place_bid(action)
                choice = action
            else:
                rnd.play_card(action)
                choice = card_to_str(action, unicode_suit=False)
            row = dict(name=case["name"], choice=choice)
            if hasattr(agent, "probabilities"):
                row["policy_probabilities"] = {
                    str(a) if view.phase == Phase.BIDDING else card_to_str(a): prob
                    for a, prob in agent.probabilities(view).items()
                }
            if "expected" in case:
                row.update(expected=case["expected"], passed=choice == case["expected"])
            rows.append(row)
        report[name] = dict(cases=rows, opening_bids=opening_bids(agent, seed))
    return report


def sample_world(rnd, rng):
    """Sample unseen cards uniformly, rejecting hands inconsistent with public play."""
    seat = rnd.current_player
    past = [play for trick in rnd.completed_tricks for play in trick.plays] + rnd.current_trick
    known = {rnd.trump_card, *rnd.hands[seat], *(c for _, c in past)}
    unseen = [c for c in full_deck() if c not in known]
    for _ in range(10000):
        rng.shuffle(unseen)
        hands = [[c for player, c in past if player == i] for i in range(4)]
        offset = 0
        for i, hand in enumerate(hands):
            if i == seat:
                hand.extend(rnd.hands[i])
            else:
                count = rnd.hand_size - len(hand)
                hand.extend(unseen[offset:offset + count])
                offset += count
        world = OhHellRound.from_deal(hands, rnd.trump_card, rnd.dealer)
        while world.phase == Phase.BIDDING:
            world.place_bid(rnd.bids[world.current_player])
        for _, card in past:
            if card not in world.legal_cards():
                break
            world.play_card(card)
        else:
            return world
    raise ValueError("Too few compatible deals for rejection sampling")


def rollouts(rnd, agent, samples, seed):
    """Force every legal play on identical deals, using one frozen policy thereafter."""
    from copy import deepcopy
    from oh_hell.evaluation import estimate

    if rnd.phase != Phase.PLAYING or samples < 2:
        raise ValueError("Need a playing position and at least two samples")
    rng = random.Random(seed)
    seat = rnd.current_player
    view = perspective(rnd)
    preferred = agent.choose(view, random.Random(seed))
    scores = {card: [] for card in rnd.legal_cards()}
    for i in range(samples):
        world = sample_world(view, rng)
        for card in scores:
            branch = deepcopy(world)
            branch.play_card(card)
            stream = random.Random(f"{seed}/play/{i}")
            while branch.phase == Phase.PLAYING:
                branch.play_card(agent.choose(perspective(branch), stream))
            scores[card].append(branch.round_scores[seat])
    return {
        card_to_str(card): dict(
            preferred=card == preferred,
            exact=sum(p > 0 for p in points) / samples,
            points=estimate(points),
            gain_vs_preferred=estimate([a - b for a, b in zip(points, scores[preferred])]),
        )
        for card, points in scores.items()
    }
