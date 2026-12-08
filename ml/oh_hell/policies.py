"""Opponent policies for Oh Hell training, self-play, and evaluation."""

from __future__ import annotations

import copy
import random
from typing import Any, Optional, Protocol

import numpy as np
import torch
from torch import nn

from oh_hell.cards import rank_of, suit_of
from oh_hell.encoding import (
    BID_ACTION_OFFSET,
    NUM_CARD_ACTIONS,
    SLICE_BIDS,
    SLICE_LEAD_SUIT,
    SLICE_MY_HAND,
    SLICE_TRICKS_WON,
    SLICE_TRUMP_SUIT,
    IDX_HAND_SIZE,
    IDX_PHASE,
    bid_to_action,
    card_to_action,
)


class Policy(Protocol):
    """Any agent that picks a legal action from (obs, action_mask, rng)."""

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int: ...


class RandomPolicy:
    """Uniformly samples among legal actions (sanest bottom-line benchmark)."""

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int:
        legal = np.flatnonzero(action_mask)
        return int(legal[rng.randrange(len(legal))])


class HeuristicPolicy:
    """Simple hand-crafted rule-of-thumb bot used as an evaluation benchmark.

    - Bidding: counts high cards (A, K) and high trumps, capped to legal bids.
    - Playing:
        * If we still need more tricks (`tricks_won < bid`): play our highest
          legal trump if available, else our highest-ranked legal card.
        * If we have already hit or exceeded our bid (`tricks_won >= bid`):
          dump our lowest-ranked non-trump card (or lowest trump if forced).
    """

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int:
        legal = np.flatnonzero(action_mask)
        is_playing = obs[IDX_PHASE] > 0.5
        trump_suit = int(np.argmax(obs[SLICE_TRUMP_SUIT]))

        if not is_playing:
            hand_cards = np.flatnonzero(obs[SLICE_MY_HAND] > 0.5)
            expected_tricks = 0.0
            for card in hand_cards:
                c = int(card)
                s = int(suit_of(c))
                r = rank_of(c)  # 0=2 .. 12=A
                if s == trump_suit:
                    if r >= 10:  # Q, K, A of trump
                        expected_tricks += 0.9
                    elif r >= 7:  # 9, 10, J of trump
                        expected_tricks += 0.55
                    else:
                        expected_tricks += 0.3
                else:
                    if r == 12:  # Ace off-suit
                        expected_tricks += 0.75
                    elif r == 11:  # King off-suit
                        expected_tricks += 0.35

            desired_bid = int(round(expected_tricks))
            legal_bids = [int(a) - BID_ACTION_OFFSET for a in legal]
            # Pick legal bid closest to desired_bid
            chosen_bid = min(legal_bids, key=lambda b: abs(b - desired_bid))
            return bid_to_action(chosen_bid)

        # Trick-taking phase
        my_bid = round(float(obs[SLICE_BIDS.start]) * 10.0)
        my_tricks = round(float(obs[SLICE_TRICKS_WON.start]) * 10.0)
        need_tricks = my_tricks < my_bid

        legal_cards = [int(a) for a in legal if a < NUM_CARD_ACTIONS]
        if need_tricks:
            # Prefer high trump or high card of any legal suit
            chosen = max(
                legal_cards,
                key=lambda c: (1 if int(suit_of(c)) == trump_suit else 0, rank_of(c)),
            )
        else:
            # Try to lose the trick: prefer lowest non-trump, else lowest trump
            chosen = min(
                legal_cards,
                key=lambda c: (1 if int(suit_of(c)) == trump_suit else 0, rank_of(c)),
            )
        return card_to_action(chosen)


class ActorNet(nn.Module):
    """Lightweight actor-only PyTorch network (obs[339] -> raw logits[63]).

    Used both for fast self-play opponent inference (skipping the Critic and
    SB3 wrapper overhead) and as the exact module exported to ONNX for the browser.
    """

    def __init__(self, policy_net: nn.Module, action_net: nn.Module) -> None:
        super().__init__()
        self.policy_net = policy_net
        self.action_net = action_net

    def forward(self, obs: torch.Tensor) -> torch.Tensor:
        return self.action_net(self.policy_net(obs))


def extract_actor_net(policy_or_model: Any, clone: bool = True) -> ActorNet:
    """Extract the actor MLP from a `MaskablePPO` model (or its `.policy`)."""
    policy = getattr(policy_or_model, "policy", policy_or_model)
    policy_net = policy.mlp_extractor.policy_net
    action_net = policy.action_net
    if clone:
        policy_net = copy.deepcopy(policy_net).cpu()
        action_net = copy.deepcopy(action_net).cpu()
    actor = ActorNet(policy_net, action_net)
    actor.eval()
    return actor


class SB3PolicyWrapper:
    """Fast actor-only wrapper around a `MaskablePPO` model or `ActorNet`."""

    def __init__(
        self,
        policy_or_model: Any,
        deterministic: bool = False,
        clone: bool = False,
    ) -> None:
        if isinstance(policy_or_model, ActorNet):
            self.actor = policy_or_model
        else:
            self.actor = extract_actor_net(policy_or_model, clone=clone)
        self.deterministic = deterministic

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int:
        with torch.inference_mode():
            logits = self.actor(torch.from_numpy(obs))
            mask_t = torch.from_numpy(action_mask)
            masked_logits = logits.masked_fill(~mask_t, -1e9)
            if self.deterministic:
                return int(torch.argmax(masked_logits).item())
            probs = torch.softmax(masked_logits, dim=-1)
            return int(torch.multinomial(probs, num_samples=1).item())


class SelfPlayOpponentPool:
    """Manages opponent sampling for self-play training.

    Each episode, each opponent seat samples from:
    - The latest policy snapshot (with probability `latest_prob`),
    - An older historical snapshot from the pool (preventing overfitting),
    - Or a fallback policy (e.g. RandomPolicy) before the first snapshot exists.
    """

    def __init__(
        self,
        max_snapshots: int = 16,
        latest_prob: float = 0.75,
        random_prob: float = 0.05,
        fallback: Optional[Policy] = None,
    ) -> None:
        self.max_snapshots = max_snapshots
        self.latest_prob = latest_prob
        self.random_prob = random_prob
        self.fallback: Policy = fallback or RandomPolicy()
        self.snapshots: list[SB3PolicyWrapper] = []

    def add_snapshot(self, model: Any) -> None:
        """Clone the model's current actor weights into a frozen inference snapshot."""
        frozen_actor = extract_actor_net(model, clone=True)
        self.snapshots.append(SB3PolicyWrapper(frozen_actor, deterministic=False))
        if len(self.snapshots) > self.max_snapshots:
            # Drop the oldest snapshot (keep a diverse recent window)
            self.snapshots.pop(0)

    def sample_policy(self, rng: random.Random) -> Policy:
        if not self.snapshots or rng.random() < self.random_prob:
            return self.fallback
        if len(self.snapshots) == 1 or rng.random() < self.latest_prob:
            return self.snapshots[-1]
        return self.snapshots[rng.randrange(len(self.snapshots) - 1)]
