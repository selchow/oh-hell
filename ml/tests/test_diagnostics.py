import json

import numpy as np
import torch

from oh_hell.diagnostics import choice_metrics
from oh_hell.encoding import IDX_HAND_SIZE, IDX_PHASE
from train import parse_args, train


def test_masked_entropy_excludes_forced_moves():
    obs = np.zeros((3, 475))
    obs[:, IDX_HAND_SIZE] = [.1, .1, .3]
    obs[:, IDX_PHASE] = [0, 1, 1]
    p = np.array([[.5, .5, 0], [1., 0, 0], [0, 1., 0]])
    masks = np.array([[1, 1, 0], [1, 0, 0], [1, 1, 1]], dtype=bool)
    result = choice_metrics(obs, masks, p)
    assert result["bid"]["relative_entropy"] == 1
    assert result["play"]["relative_entropy"] == 0
    assert result["play"]["choices"] == 1
    assert result["play"]["by_size"]["1"] == dict(decisions=1, choices=0)


def test_diagnostics_are_read_only_and_capture_last_update(tmp_path):
    def run(interval):
        return train(parse_args([
            "--suit-policy", "--net-width", "32", "--net-depth", "3",
            "--n-envs", "32", "--timesteps", "16384", "--seed", "55",
            "--eval-rounds", "1", "--snapshot-every", "8192",
            "--diagnostics-every", str(interval), "--save-path", str(tmp_path/f"{interval}.zip")
        ]))
    plain, logged = run(0), run(100000)
    for key, value in plain.policy.state_dict().items():
        assert torch.equal(value, logged.policy.state_dict()[key]), key
    assert not (tmp_path/"0.diagnostics.jsonl").exists()
    rows = list(map(json.loads, (tmp_path/"100000.diagnostics.jsonl").read_text().splitlines()))
    assert [r["step"] for r in rows] == [8192, 16384]
    assert rows[0]["learning_rate"] > rows[1]["learning_rate"]
    for row in rows:
        assert row["bid"]["decisions"] + row["play"]["decisions"] == 8192
        assert row["approx_kl"] >= 0
        assert 0 <= row["clip_fraction"] <= 1
        assert 0 < row["grad_norm_after_clip"] <= .50001
        assert row["optimizer_steps"] == 96
        assert row["grad_norm_max"] >= row["grad_norm_p95"]
        assert 0 < row["grad_scale"] <= 1
        assert row["actor_grad_norm"] > 0 and row["critic_grad_norm"] > 0
        assert row["actor_update_norm"] > 0 and row["critic_update_norm"] > 0


def test_known_gradients_joint_clipping_and_adam_steps():
    from types import SimpleNamespace
    import pytest
    from oh_hell.diagnostics import UpdateProbe

    policy = torch.nn.Module()
    policy.mlp_extractor = SimpleNamespace(policy_net=torch.nn.Identity(),
                                           value_net=torch.nn.Identity())
    policy.action_net = torch.nn.Linear(1, 1, bias=False)
    policy.value_net = torch.nn.Linear(1, 1, bias=False)
    policy.optimizer = torch.optim.Adam(policy.parameters(), lr=.01)
    a, c = policy.action_net.weight, policy.value_net.weight
    probe = UpdateProbe(policy, .5)
    for actor, critic in ((.3, .4), (.3, 4.), (0., 0.), (.01, .02)):
        policy.optimizer.zero_grad()
        # The first case is exactly at the cap, the last case is below.
        (actor * a + critic * c).sum().backward()
        norm = torch.nn.utils.clip_grad_norm_(policy.parameters(), .5)
        old_a, old_c = a.item(), c.item()
        policy.optimizer.step()
        row = probe.steps[-1]
        assert row["actor_grad_norm"] == pytest.approx(actor)
        assert row["critic_grad_norm"] == pytest.approx(critic)
        assert row["grad_norm_before_clip"] == pytest.approx(norm.item())
        assert row["grad_over_limit"] == (norm.item() > .5)
        assert row["grad_scale"] == pytest.approx(min(1., .5/(norm.item()+1e-6)))
        assert row["grad_norm_after_clip"] == pytest.approx(min(.5, norm.item()), abs=2e-6)
        assert row["actor_update_norm"] == pytest.approx(abs(a.item()-old_a))
        assert row["critic_update_norm"] == pytest.approx(abs(c.item()-old_c))
        assert row["update_norm"] == pytest.approx(np.hypot(a.item()-old_a, c.item()-old_c))
    assert probe.steps[1]["actor_under_joint_over"] == 1
    assert probe.steps[2]["update_norm"] > 0  # Adam still has momentum.
    assert probe.summary()["grad_norm_max"] > 4
    probe.close()
    policy.optimizer.step()
    assert len(probe.steps) == 4


def test_epoch_count(tmp_path):
    import pytest
    assert parse_args([]).epochs == 6
    with pytest.raises(SystemExit):
        parse_args(["--epochs", "0"])
    for epochs in (2, 4, 8):
        train(parse_args([
            "--epochs", str(epochs), "--n-envs", "32", "--timesteps", "8192",
            "--net-width", "32", "--eval-rounds", "1", "--diagnostics-every", "8192",
            "--save-path", str(tmp_path/f"{epochs}.zip")]))
        row = json.loads((tmp_path/f"{epochs}.diagnostics.jsonl").read_text())
        assert row["config"]["n_epochs"] == epochs
        assert row["optimizer_steps"] == 16 * epochs


def test_minibatch_updates(tmp_path):
    import pytest
    assert parse_args([]).batch_size == 512
    with pytest.raises(SystemExit):
        parse_args(["--batch-size", "1"])
    for size, updates in [(256, 192), (1024, 48)]:
        train(parse_args([
            "--batch-size", str(size), "--n-envs", "32", "--timesteps", "8192",
            "--net-width", "32", "--eval-rounds", "1", "--diagnostics-every", "8192",
            "--save-path", str(tmp_path/f"{size}.zip")]))
        row = json.loads((tmp_path/f"{size}.diagnostics.jsonl").read_text())
        assert row["config"]["batch_size"] == size
        assert row["optimizer_steps"] == updates


def test_gae_lambda(tmp_path):
    import pytest
    assert parse_args([]).gae_lambda == 0.95
    for invalid in ["-0.1", "1.1", "nan"]:
        with pytest.raises(SystemExit):
            parse_args(["--gae-lambda", invalid])
    for value in [0.90, 1.0]:
        train(parse_args([
            "--gae-lambda", str(value), "--n-envs", "32", "--timesteps", "8192",
            "--net-width", "32", "--eval-rounds", "1", "--diagnostics-every", "8192",
            "--save-path", str(tmp_path/f"{value}.zip")]))
        row = json.loads((tmp_path/f"{value}.diagnostics.jsonl").read_text())
        assert row["config"]["gae_lambda"] == value
        assert row["config"]["gamma"] == 1.0


def test_gradient_cap(tmp_path):
    import pytest
    assert parse_args([]).max_grad_norm == 0.5
    for invalid in ["0", "-1", "inf", "nan"]:
        with pytest.raises(SystemExit):
            parse_args(["--max-grad-norm", invalid])
    train(parse_args([
        "--max-grad-norm", "1.0", "--n-envs", "32", "--timesteps", "8192",
        "--net-width", "32", "--eval-rounds", "1", "--diagnostics-every", "8192",
        "--save-path", str(tmp_path/"cap.zip")]))
    row = json.loads((tmp_path/"cap.diagnostics.jsonl").read_text())
    assert row["config"]["max_grad_norm"] == 1.0
    assert row["config"]["gae_lambda"] == 0.95


def test_sampled_bids_separate_from_favorite_and_card_actions():
    from oh_hell.encoding import BID_ACTION_OFFSET as offset
    obs = np.zeros((3, 475))
    obs[:, IDX_HAND_SIZE] = .4
    obs[:, IDX_PHASE] = [0, 1, 0]
    p = np.zeros((3, offset+11))
    p[[0, 2], offset+2:offset+5] = [.75, 0, .25]
    p[1, 3] = 1
    actions = np.array([offset+4, 3, offset+2]).reshape(1, 3, 1)
    stats = choice_metrics(obs, p > 0, p, actions)["bid"]["by_size"]["4"]
    assert stats["sampled_counts"] == [0, 0, 1, 0, 1]
    assert stats["greedy_counts"] == [0, 0, 2, 0, 0]
    assert stats["mean_probabilities"] == [0, 0, .75, 0, .25]


def test_bid_schedule_logged_at_update_boundaries(tmp_path):
    import pytest
    flags = ["--include-voids", "--suit-policy", "--initial-entropy", ".02",
             "--entropy-decay-steps", "16384", "--ent-coef", ".005",
             "--n-envs", "32", "--timesteps", "32768", "--net-width", "32",
             "--eval-rounds", "1", "--diagnostics-every", "8192",
             "--save-path", str(tmp_path/"model.zip")]
    with pytest.raises(SystemExit):
        parse_args(flags + ["--bid-initial-entropy", ".08"])
    train(parse_args(flags + ["--bid-initial-entropy", ".08", "--bid-decay-steps", "32768"]))
    rows = list(map(json.loads, (tmp_path/"model.diagnostics.jsonl").read_text().splitlines()))
    assert [r["entropy_coefficient"] for r in rows] == pytest.approx([.0125, .005, .005, .005])
    assert [r["bid_entropy_coefficient"] for r in rows] == pytest.approx([.06125, .0425, .02375, .005])
