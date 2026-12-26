import numpy as np
import pytest
import torch
from torch import nn
from stable_baselines3.common.vec_env import DummyVecEnv

from oh_hell.encoding import ACTION_SPACE_SIZE, VOID_OBS_SIZE
from oh_hell.env import OhHellEnv
from oh_hell.multicore import GroupedVecEnv
from oh_hell.policies import ActorNet, SB3PolicyWrapper, SelfPlayOpponentPool


def test_uneven_groups_match_serial_across_snapshot_eviction():
    pool = SelfPlayOpponentPool(max_snapshots=2, latest_prob=0.5)
    config = dict(hand_sizes=tuple(range(1, 11)), include_voids=True)
    serial = DummyVecEnv([lambda: OhHellEnv(**config, opponent_sampler=pool.sample_policy)] * 7)
    parallel = GroupedVecEnv(7, 2, config, pool, 61)
    try:
        for env in (serial, parallel):
            env.seed(61)
        np.testing.assert_array_equal(serial.reset(), parallel.reset())
        rng = np.random.default_rng(61)
        finished = 0
        for step in range(150):
            if step % 13 == 12:
                head = nn.Linear(VOID_OBS_SIZE, ACTION_SPACE_SIZE)
                with torch.no_grad():
                    head.weight.zero_()
                    head.bias.copy_((-1)**step * torch.arange(ACTION_SPACE_SIZE))
                actor = SB3PolicyWrapper(ActorNet(nn.Identity(), head), deterministic=True)
                pool.append_snapshot(actor)
                parallel.publish(actor, len(pool.snapshots))
            masks = serial.env_method("action_masks")
            np.testing.assert_array_equal(masks, parallel.env_method("action_masks"))
            actions = np.array([rng.choice(np.flatnonzero(m)) for m in masks])
            expected, actual = serial.step(actions), parallel.step(actions)
            for left, right in zip(expected, actual):
                np.testing.assert_equal(left, right)
            assert serial.reset_infos == parallel.reset_infos
            finished += actual[2].sum()
        assert finished > 100
    finally:
        serial.close()
        parallel.close()
    assert all(p.exitcode == 0 for p in parallel.processes)


def test_worker_error_reaches_parent():
    env = GroupedVecEnv(2, 1, dict(hand_sizes=(2,)), SelfPlayOpponentPool(), 61)
    try:
        with pytest.raises(RuntimeError, match="Call reset"):
            env.step([0, 0])
    finally:
        env.close()
    assert not env.processes[0].is_alive()


def test_simulation_is_opt_in_and_rejects_invalid_combinations():
    from train import parse_args

    assert parse_args([]).sim_workers == 0
    for extra in (["--sim-workers", "-1"], ["--sim-workers", "9"],
                  ["--sim-workers", "1", "--batch-opponents"]):
        with pytest.raises(SystemExit):
            parse_args(extra)


def test_multicore_train_and_reload(tmp_path):
    from train import MaskablePPO, parse_args, train

    path = tmp_path / "mini.zip"
    args = parse_args([
        "--n-envs", "32", "--sim-workers", "2", "--net-width", "16",
        "--net-depth", "3", "--include-voids", "--hand-sizes", "3",
        "--timesteps", "8192", "--snapshot-every", "2048",
        "--eval-every", "8192", "--eval-rounds", "2", "--milestones", "4096",
        "--save-path", str(path),
    ])
    model = train(args)
    assert model.get_env().closed
    assert MaskablePPO.load(tmp_path / "mini_4096.zip", device="cpu").num_timesteps == 4096
    restored = MaskablePPO.load(path, device="cpu")
    assert restored.num_timesteps == 8192
    for name, value in model.policy.state_dict().items():
        assert torch.equal(value, restored.policy.state_dict()[name])


def test_matched_multicore_plan():
    from train import parse_args
    from train_multicore import plan, SEEDS, KEYS

    jobs = plan()
    assert len(jobs) == 8
    for i, seed in enumerate(SEEDS):
        names = [f"{k}-{seed}" for k in KEYS]
        assert list(jobs)[2*i:2*i+2] == (names if i % 2 == 0 else names[::-1])
        a, b = [parse_args(jobs[n]) for n in names]
        assert a.seed == seed and a.sim_workers == 0 and a.n_envs == 32
        assert a.timesteps == a.milestones[-1] == 20_000_000
        assert a.save_path != b.save_path
        assert vars(b) == dict(vars(a), sim_workers=4, save_path=b.save_path)
