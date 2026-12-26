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
