"""Tests for OhHellEnv, opponent policies, and MaskablePPO compatibility."""

from __future__ import annotations

import random

import numpy as np
from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker

from oh_hell.encoding import ACTION_SPACE_SIZE, OBS_SIZE
from oh_hell.env import OhHellEnv
from oh_hell.policies import (
    HeuristicPolicy,
    RandomPolicy,
    SB3PolicyWrapper,
    SelfPlayOpponentPool,
)


def test_env_episode_lifecycle_and_rewards() -> None:
    env = OhHellEnv(hand_sizes=(5,), seed=42)
    rng = random.Random(42)

    for _ in range(30):
        obs, info = env.reset()
        assert obs.shape == (OBS_SIZE,)
        assert obs.dtype == np.float32
        assert info["hand_size"] == 5

        steps = 0
        terminated = False
        while not terminated:
            mask = env.action_masks()
            assert mask.shape == (ACTION_SPACE_SIZE,)
            assert mask.dtype == bool
            legal = np.flatnonzero(mask)
            assert len(legal) > 0

            action = int(legal[rng.randrange(len(legal))])
            obs, reward, terminated, truncated, step_info = env.step(action)
            assert not truncated
            steps += 1

            if not terminated:
                assert reward == 0.0
            else:
                expected_reward = step_info["round_score"] / 10.0
                assert reward == expected_reward
                assert step_info["made_bid"] == (
                    step_info["bid"] == step_info["tricks_won"]
                )

        # 1 bid step + 5 card plays = 6 agent decisions per 5-card round!
        assert steps == 6


def test_heuristic_beats_random_on_five_card_hands() -> None:
    """Sanity-check that our HeuristicPolicy meaningfully outperforms RandomPolicy."""
    heuristic = HeuristicPolicy()
    rand = RandomPolicy()
    rng = random.Random(123)

    def eval_policy(policy, n_rounds: int = 300) -> float:
        env = OhHellEnv(hand_sizes=(5,), seed=7)
        scores = []
        for _ in range(n_rounds):
            obs, _ = env.reset()
            terminated = False
            while not terminated:
                mask = env.action_masks()
                action = policy.act(obs, mask, rng)
                obs, _, terminated, _, info = env.step(action)
            scores.append(info["round_score"])
        return float(np.mean(scores))

    random_avg = eval_policy(rand)
    heuristic_avg = eval_policy(heuristic)
    # Random makes ~20-25% of bids (~2.5-3.0 pts/round); heuristic should clearly beat it.
    assert heuristic_avg > random_avg + 1.5, (
        f"Expected heuristic ({heuristic_avg:.2f}) to beat random ({random_avg:.2f})"
    )


def test_maskable_ppo_smoke_integration() -> None:
    """Verify OhHellEnv plugs directly into sb3-contrib's MaskablePPO without errors."""
    pool = SelfPlayOpponentPool()
    env = ActionMasker(
        OhHellEnv(hand_sizes=(1, 2, 3, 4, 5), opponent_sampler=pool.sample_policy, seed=0),
        lambda e: e.action_masks(),
    )

    model = MaskablePPO(
        "MlpPolicy",
        env,
        n_steps=64,
        batch_size=32,
        n_epochs=2,
        device="cpu",
        verbose=0,
    )
    model.learn(total_timesteps=128)

    # Snapshot into the self-play pool and run one more rollout using self-play opponents!
    pool.add_snapshot(model)
    assert len(pool.snapshots) == 1
    model.learn(total_timesteps=128, reset_num_timesteps=False)

    # Verify fast actor-only wrapper matches MaskablePPO.predict() deterministically.
    fast_wrapper = SB3PolicyWrapper(model, deterministic=True, clone=True)
    rng = random.Random(99)
    obs, _ = env.reset(seed=99)
    for _ in range(10):
        mask = env.action_masks()
        sb3_action, _ = model.predict(obs, action_masks=mask, deterministic=True)
        fast_action = fast_wrapper.act(obs, mask, rng)
        assert fast_action == int(sb3_action)
        obs, _, terminated, _, _ = env.step(fast_action)
        if terminated:
            obs, _ = env.reset()
