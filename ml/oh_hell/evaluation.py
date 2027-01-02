"""Paired full-match evaluation. Agents return a real bid or real card ID."""
from __future__ import annotations

import copy
import random
from dataclasses import dataclass
from statistics import mean, stdev
from typing import Protocol

import numpy as np

from oh_hell import OhHellMatch, OhHellRound, Phase
from oh_hell.encoding import (
    OBS_SIZE, VOID_OBS_SIZE, COUNT_OBS_SIZE, HISTORY_OBS_SIZE, action_to_bid, action_to_card, encode_action_mask, encode_observation,
)


class Agent(Protocol):
    def choose(self, view: OhHellRound, rng: random.Random) -> int:
        """Act from a detached round with only the current player's hand."""
        ...


def perspective(rnd: OhHellRound) -> OhHellRound:
    view = copy.copy(rnd)
    view.hands = [list(h) if i == rnd.current_player else [] for i, h in enumerate(rnd.hands)]
    for key in ("bids", "tricks_won", "played_cards", "completed_tricks", "current_trick"):
        setattr(view, key, list(getattr(rnd, key)))
    return view


class V2Agent:
    """Adapt the frozen v2 observation and canonical action format."""

    def __init__(self, policy):
        self.policy = policy

    def observation(self, view):
        return encode_observation(view)

    def choose(self, view, rng):
        obs = self.observation(view)
        mask = encode_action_mask(view)
        action = self.policy.act(obs, mask, rng)
        if view.phase == Phase.BIDDING:
            return action_to_bid(action)
        return action_to_card(action, view.trump_suit)


class OnnxPolicy:
    def __init__(self, path):
        import onnxruntime as ort

        options = ort.SessionOptions()
        options.intra_op_num_threads = 1
        self.session = ort.InferenceSession(str(path), options, providers=["CPUExecutionProvider"])

        self.width = self.session.get_inputs()[0].shape[1]
        if self.width not in (OBS_SIZE, VOID_OBS_SIZE, COUNT_OBS_SIZE, HISTORY_OBS_SIZE):
            raise ValueError(f"Unsupported feature count: {self.width}")

    def logits(self, obs, mask):
        logits = self.session.run(["logits"], {"obs": obs[None, :]})[0][0]
        if logits.shape != mask.shape or not np.isfinite(logits).all():
            raise ValueError("Invalid policy logits")
        return np.where(mask, logits, -np.inf)

    def act(self, obs, mask, rng):
        return int(np.argmax(self.logits(obs, mask)))


class OnnxAgent(V2Agent):
    def __init__(self, policy, *, hide_voids=False, hide_counts=False, hide_history=False):
        super().__init__(policy)
        self.hide_voids = hide_voids
        self.hide_counts = hide_counts
        self.hide_history = hide_history
        if hide_history and policy.width != HISTORY_OBS_SIZE:
            raise ValueError("Can only hide history on a history model")
        if hide_counts and policy.width != COUNT_OBS_SIZE:
            raise ValueError("Can only hide rank counts on a V3-B model")
        if hide_voids and policy.width < VOID_OBS_SIZE:
            raise ValueError("Can only hide void flags on a model with void flags")

    def observation(self, view):
        obs = encode_observation(view, include_voids=self.policy.width >= VOID_OBS_SIZE,
                                 include_counts=self.policy.width == COUNT_OBS_SIZE,
                                 include_history=self.policy.width == HISTORY_OBS_SIZE)
        if self.hide_voids:
            obs[OBS_SIZE:VOID_OBS_SIZE] = 0
        if self.hide_counts or self.hide_history:
            obs[VOID_OBS_SIZE:] = 0
        return obs

    def probabilities(self, view):
        mask = encode_action_mask(view)
        logits = self.policy.logits(self.observation(view), mask).astype(float)
        weights = np.exp(logits - logits.max())
        weights /= weights.sum()
        return {
            (action_to_bid(int(i)) if view.phase == Phase.BIDDING
             else action_to_card(int(i), view.trump_suit)): float(weights[i])
            for i in np.flatnonzero(mask)
        }


@dataclass(frozen=True)
class Result:
    score: int
    win: float
    rounds: tuple  # (hand size, bid, tricks won, points) in ladder order


def play(candidate: Agent, opponent: Agent, seed: int, seat: int) -> Result:
    agents = [opponent] * 4
    agents[seat] = candidate
    return play_table(agents, seed)[seat]


def play_table(agents, seed: int) -> tuple[Result, ...]:
    """Play a full match with a specified agent per seat and return all results."""
    if len(agents) != 4:
        raise ValueError("Expected four seats")
    match = OhHellMatch(rng=random.Random(seed))
    # Opponent randomness cannot change subsequent deals or another seat's RNG.
    streams = [random.Random(f"{seed}/{i}") for i in range(4)]
    rounds = [[] for _ in agents]
    while not match.is_over:
        rnd = match.current_round
        while rnd.phase != Phase.ROUND_OVER:
            player = rnd.current_player
            agent = agents[player]
            choice = agent.choose(perspective(rnd), streams[player])
            if rnd.phase == Phase.BIDDING:
                rnd.place_bid(choice)
            else:
                rnd.play_card(choice)
        for seat, history in enumerate(rounds):
            history.append((rnd.hand_size, rnd.bids[seat], rnd.tricks_won[seat], rnd.round_scores[seat]))
        match.advance_round()
    winners = match.winners()
    return tuple(Result(match.total_scores[i], int(i in winners) / len(winners), tuple(history))
                 for i, history in enumerate(rounds))


def add_bids(histogram, rounds):
    """Keep zero-count legal bids visible. Keys are starting hand sizes."""
    for n, bid, tricks, _ in rounds:
        if str(n) not in histogram:
            histogram[str(n)] = dict(counts=[0]*(n+1), made=[0]*(n+1))
        hist = histogram[str(n)]
        hist["counts"][bid] += 1
        hist["made"][bid] += int(bid == tricks)
    return histogram


def round_stats(rows):
    return dict(
        count=len(rows),
        points=mean(p for _, _, _, p in rows),
        bid=mean(b for _, b, _, _ in rows),
        exact=mean(b == t for _, b, t, _ in rows),
        too_many=mean(t > b for _, b, t, _ in rows),
        too_few=mean(t < b for _, b, t, _ in rows),
    )


def estimate(values):
    avg = mean(values)
    half = 1.96 * stdev(values) / len(values)**0.5
    return dict(mean=avg, ci95=[avg - half, avg + half])


def tournament(agents, opponent, matches, seed):
    if matches < 2:
        raise ValueError("Need at least two matches")
    report = {}
    reference = None
    for name, agent in agents.items():
        results = [play(agent, opponent, seed + i, i % 4) for i in range(matches)]
        if reference is None:
            reference = results
        rows = [row for result in results for row in result.rounds]
        report[name] = dict(
            score=estimate([r.score for r in results]),
            win_share=estimate([r.win for r in results]),
            paired_points=estimate([r.score - b.score for r, b in zip(results, reference)]),
            paired_win_share=estimate([r.win - b.win for r, b in zip(results, reference)]),
            rounds=round_stats(rows),
            bids_by_size=add_bids({}, rows),
            by_size={n: round_stats([row for row in rows if row[0] == n]) for n in range(1, 11)},
        )
    return report
