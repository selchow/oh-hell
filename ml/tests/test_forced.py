"""Regression checks for forced turns by snapshot opponents."""
import random
from unittest.mock import patch

import numpy as np
import pytest
import torch
from torch import nn

from oh_hell import env
from oh_hell.encoding import ACTION_SPACE_SIZE, VOID_OBS_SIZE, encode_action_mask
from oh_hell.policies import ActorNet, SB3PolicyWrapper


@pytest.mark.parametrize("deterministic", [True, False])
def test_forced_matches_network_and_next_draw(deterministic):
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(5354)
        actor = ActorNet(nn.Identity(), nn.Linear(VOID_OBS_SIZE, ACTION_SPACE_SIZE))
        wrapper = SB3PolicyWrapper(actor, deterministic=deterministic)
        obs = np.ones(VOID_OBS_SIZE, dtype=np.float32)
        for action in range(52):
            mask = np.zeros(ACTION_SPACE_SIZE, dtype=bool)
            mask[action] = True
            state = torch.get_rng_state()
            assert wrapper.act(obs, mask, random.Random(1)) == action
            expected = torch.get_rng_state()
            torch.set_rng_state(state)
            assert wrapper.forced_action(mask) == action
            assert torch.equal(torch.get_rng_state(), expected)


def test_opponents_skip_only_forced_observations_and_keep_learner_transitions():
    actor = ActorNet(nn.Identity(), nn.Linear(VOID_OBS_SIZE, ACTION_SPACE_SIZE))
    wrapper = SB3PolicyWrapper(actor, deterministic=True)
    table = env.OhHellEnv(hand_sizes=(1,), include_voids=True,
                          opponent_sampler=lambda rng: wrapper, seed=53)
    encode = env.encode_observation
    calls = []

    def observe(rnd, **kwargs):
        seat = kwargs["seat"]
        calls.append((seat == table.agent_seat, int(encode_action_mask(rnd, seat).sum())))
        return encode(rnd, **kwargs)

    with patch.object(env, "encode_observation", observe), patch.object(
            actor, "forward", wraps=actor.forward) as forward:
        table.reset()
        _, reward, done, _, _ = table.step(int(np.flatnonzero(table.action_masks())[0]))
        assert not done and reward == 0
        _, reward, done, _, info = table.step(int(np.flatnonzero(table.action_masks())[0]))
        assert done and reward == info["round_score"] / 10
        assert forward.call_count == 3  # Only the opponents' bids.
    assert [count for learner, count in calls if learner] == [2, 1, 0]
    assert [count for learner, count in calls if not learner] == [2, 2, 2]


def test_other_policies_still_receive_forced_calls():
    calls = []

    class StatefulOpponent:
        def act(self, obs, mask, rng):
            calls.append(int(mask.sum()))
            return int(np.flatnonzero(mask)[0])

    table = env.OhHellEnv(hand_sizes=(1,), opponent_sampler=lambda rng: StatefulOpponent())
    table.reset(seed=54)
    for _ in range(2):
        table.step(int(np.flatnonzero(table.action_masks())[0]))
    assert calls == [2, 2, 2, 1, 1, 1]
