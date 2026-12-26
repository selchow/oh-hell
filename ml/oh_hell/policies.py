"""Opponent policies for Oh Hell training, self-play, and evaluation."""

from __future__ import annotations

import copy
import random
from typing import Any, Optional

import numpy as np
import torch
from torch import nn

from oh_hell.baselines import HeuristicPolicy, Policy, RandomPolicy


class ActorNet(nn.Module):
    """Lightweight actor-only PyTorch network (obs[features] -> raw logits[63]).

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

    def act_batch(self, observations: np.ndarray, masks: np.ndarray) -> list[int]:
        """Evaluate a batch of independent decisions using this frozen actor."""
        with torch.inference_mode():
            logits = self.actor(torch.from_numpy(observations))
            masked = logits.masked_fill(~torch.from_numpy(masks), -torch.inf)
            if self.deterministic:
                return masked.argmax(dim=1).tolist()
            return torch.multinomial(masked.softmax(dim=1), 1).flatten().tolist()

    def forced_action(self, action_mask: np.ndarray) -> int:
        """Single legal move. Keep the draw so later self-play samples stay aligned."""
        if self.deterministic:
            return int(action_mask.argmax())
        with torch.inference_mode():
            # Same 63 probabilities and RNG consumption as masked softmax.
            probs = torch.from_numpy(action_mask).float()
            return int(torch.multinomial(probs, num_samples=1).item())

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
        self.append_snapshot(SB3PolicyWrapper(frozen_actor, deterministic=False))

    def append_snapshot(self, snapshot: SB3PolicyWrapper) -> None:
        self.snapshots.append(snapshot)
        if len(self.snapshots) > self.max_snapshots:
            # Drop the oldest snapshot (keep a diverse recent window)
            self.snapshots.pop(0)

    def sample_policy(self, rng: random.Random) -> Policy:
        if not self.snapshots or rng.random() < self.random_prob:
            return self.fallback
        if len(self.snapshots) == 1 or rng.random() < self.latest_prob:
            return self.snapshots[-1]
        return self.snapshots[rng.randrange(len(self.snapshots) - 1)]
