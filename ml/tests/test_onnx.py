"""Tests verifying ONNX export, self-contained single-file output, and PyTorch parity."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
import onnxruntime as ort
from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker

from export_onnx import (
    export_actor_to_onnx,
    generate_parity_fixtures,
    masked_softmax,
    verify_onnx_parity,
)
from oh_hell.encoding import ACTION_SPACE_SIZE, OBS_SIZE, VOID_OBS_SIZE, COUNT_OBS_SIZE
from oh_hell.env import OhHellEnv
from oh_hell.policies import extract_actor_net


@pytest.mark.parametrize("width", [OBS_SIZE, VOID_OBS_SIZE, COUNT_OBS_SIZE])
def test_onnx_export_and_parity(tmp_path: Path, width: int) -> None:
    env = ActionMasker(OhHellEnv(hand_sizes=(5,), seed=0, include_voids=width >= VOID_OBS_SIZE, include_counts=width == COUNT_OBS_SIZE), lambda e: e.action_masks())
    model = MaskablePPO(
        "MlpPolicy",
        env,
        n_steps=32,
        batch_size=16,
        n_epochs=1,
        policy_kwargs=dict(net_arch=dict(pi=[64, 64], vf=[64, 64])),
        device="cpu",
        verbose=0,
    )
    actor = extract_actor_net(model, clone=True)

    onnx_path = tmp_path / "test_bot.onnx"
    export_actor_to_onnx(actor, onnx_path)

    # Must be a single self-contained file (no external .data sidecar)
    assert onnx_path.exists()
    assert not (tmp_path / "test_bot.onnx.data").exists()

    max_diff = verify_onnx_parity(actor, onnx_path, num_samples=16)
    assert max_diff < 1e-5

    # Verify masked_softmax + fixtures generation end-to-end
    fixtures = generate_parity_fixtures(onnx_path, num_cases=6, seed=77)
    assert len(fixtures) == 6
    for f in fixtures:
        assert len(f["expectedObs"]) == width
        assert len(f["expectedMask"]) == ACTION_SPACE_SIZE
        probs = np.array(f["expectedProbs"], dtype=np.float32)
        mask = np.array(f["expectedMask"], dtype=bool)
        assert probs.shape == (ACTION_SPACE_SIZE,)
        assert np.isclose(np.sum(probs), 1.0, atol=1e-4)
        assert np.all(probs[~mask] == 0.0)
        assert mask[f["expectedBestAction"]]

    # Verify dynamic batch size works (batch=1 and batch=4)
    session = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    for batch in (1, 4):
        dummy = np.zeros((batch, width), dtype=np.float32)
        (out,) = session.run(["logits"], {"obs": dummy})
        assert out.shape == (batch, ACTION_SPACE_SIZE)
