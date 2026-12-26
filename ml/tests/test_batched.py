import numpy as np
import pytest
import torch
from torch import nn
from sb3_contrib.common.wrappers import ActionMasker
from stable_baselines3.common.vec_env import DummyVecEnv

from oh_hell.batched import BatchedOpponentVecEnv
from oh_hell.encoding import ACTION_SPACE_SIZE, VOID_OBS_SIZE
from oh_hell.env import OhHellEnv
from oh_hell.policies import ActorNet, RandomPolicy, SB3PolicyWrapper


def snapshot(sign, deterministic=True):
    head = nn.Linear(VOID_OBS_SIZE, ACTION_SPACE_SIZE)
    with torch.no_grad():
        head.weight.zero_()
        head.bias.copy_(sign * torch.arange(ACTION_SPACE_SIZE))
    return SB3PolicyWrapper(ActorNet(nn.Identity(), head), deterministic=deterministic)


def test_mixed_tables_match_serial_through_resets():
    # Opposite rankings catch accidental sharing of one snapshot across seats.
    high, low = snapshot(1), snapshot(-1)
    opponents = [high, low, RandomPolicy()]
    seen = set()

    def factory():
        return ActionMasker(OhHellEnv(
            hand_sizes=tuple(range(1, 11)), include_voids=True,
            opponent_sampler=lambda rng: rng.choice(opponents),
        ), lambda e: e.action_masks())

    for opponent in (high, low):
        original = opponent.act_batch

        def record(obs, masks, fn=original, who=opponent):
            seen.add(who)
            assert len(obs) >= 2 and (masks.sum(axis=1) > 1).all()
            return fn(obs, masks)

        opponent.act_batch = record
    serial, batched = [cls([factory]*32) for cls in (DummyVecEnv, BatchedOpponentVecEnv)]
    serial.seed(55)
    batched.seed(55)
    np.testing.assert_array_equal(serial.reset(), batched.reset())
    rng = np.random.default_rng(55)
    finished = 0
    for _ in range(100):
        masks = np.stack(serial.env_method("action_masks"))
        np.testing.assert_array_equal(masks, np.stack(batched.env_method("action_masks")))
        actions = np.array([rng.choice(np.flatnonzero(m)) for m in masks])
        a, b = serial.step(actions), batched.step(actions)
        for left, right in zip(a[:3], b[:3]):
            np.testing.assert_array_equal(left, right)
        for left, right in zip(a[3], b[3]):
            np.testing.assert_equal(left, right)
        assert serial.reset_infos == batched.reset_infos
        finished += a[2].sum()
    assert finished > 300
    assert seen == {high, low}


def test_sampling_masks_and_probabilities():
    opponent = snapshot(1, False)
    obs = np.zeros((4096, VOID_OBS_SIZE), dtype=np.float32)
    masks = np.zeros((len(obs), ACTION_SPACE_SIZE), dtype=bool)
    masks[::2, 1:3] = True
    masks[1::2, 55:57] = True
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(59)
        actions = opponent.act_batch(obs, masks)
    assert masks[np.arange(len(actions)), actions].all()
    for offset, action in [(0, 2), (1, 56)]:
        assert np.mean(np.array(actions[offset::2]) == action) == pytest.approx(0.731, abs=.04)


def test_batch_plan_matches_environment_controls():
    from train import parse_args
    from train_opponents import SEEDS, control, plan
    assert len(plan()) == 4
    for seed in SEEDS:
        original = parse_args(control.plan()[f"env32-{seed}"])
        batched = parse_args(plan()[f"batched-{seed}"])
        assert not original.batch_opponents
        assert original.save_path != batched.save_path
        assert vars(batched) == dict(vars(original), batch_opponents=True, save_path=batched.save_path)
