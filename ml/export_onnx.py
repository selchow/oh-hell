"""Export a trained MaskablePPO Oh Hell model to a single self-contained ONNX file.

Also verifies 100% numerical parity between PyTorch and ONNX Runtime, and
optionally emits cross-language JSON test fixtures so the TypeScript web client
can verify its own rules engine, state encoder, and ONNX Runtime Web inference.

Usage:
    ml/.venv/bin/python ml/export_onnx.py \
        --checkpoint ml/checkpoints/oh_hell_v1.zip \
        --output ml/checkpoints/oh_hell_v1.onnx \
        --fixtures ml/checkpoints/parity_fixtures.json
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any, Optional

import numpy as np
import onnx
import onnxruntime as ort
import torch
from sb3_contrib import MaskablePPO

from oh_hell.encoding import (
    ACTION_SPACE_SIZE,
    OBS_SIZE,
    VOID_OBS_SIZE, COUNT_OBS_SIZE, HISTORY_OBS_SIZE,
    apply_action,
    encode_action_mask,
    encode_observation,
)
from oh_hell.engine import OhHellRound, Phase
from oh_hell.policies import ActorNet, extract_actor_net


def masked_softmax(logits: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Compute stable masked softmax over raw action logits."""
    masked = np.where(mask, logits, -1e9)
    max_val = np.max(masked, axis=-1, keepdims=True)
    exp = np.where(mask, np.exp(masked - max_val), 0.0)
    total = np.sum(exp, axis=-1, keepdims=True)
    return (exp / total).astype(np.float32)


def actor_input_size(actor):
    net = actor.policy_net
    return net.in_features if hasattr(net, "in_features") else net[0].in_features


def export_actor_to_onnx(
    actor: ActorNet,
    output_path: Path,
    opset_version: int = 17,
) -> Path:
    """Export `ActorNet` (obs[batch, features] -> logits[batch, 63]) to a single .onnx file."""
    actor = actor.cpu().eval()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    dummy_obs = torch.zeros((1, actor_input_size(actor)), dtype=torch.float32)

    torch.onnx.export(
        actor,
        (dummy_obs,),
        str(output_path),
        export_params=True,
        opset_version=opset_version,
        do_constant_folding=True,
        input_names=["obs"],
        output_names=["logits"],
        dynamic_axes={
            "obs": {0: "batch"},
            "logits": {0: "batch"},
        },
        dynamo=False,
    )

    # Validate the exported graph with ONNX's official checker.
    model_proto = onnx.load(str(output_path))
    onnx.checker.check_model(model_proto)
    return output_path


def verify_onnx_parity(
    actor: ActorNet,
    onnx_path: Path,
    num_samples: int = 32,
    atol: float = 1e-5,
) -> float:
    """Verify ONNX Runtime outputs match PyTorch ActorNet within `atol`.

    Returns the maximum absolute difference across all tested logits.
    """
    session = ort.InferenceSession(
        str(onnx_path),
        providers=["CPUExecutionProvider"],
    )
    rng = np.random.default_rng(1234)
    sample_obs = rng.uniform(0.0, 1.0, size=(num_samples, actor_input_size(actor))).astype(np.float32)

    with torch.inference_mode():
        pt_logits = actor(torch.from_numpy(sample_obs)).numpy()

    (ort_logits,) = session.run(["logits"], {"obs": sample_obs})
    max_diff = float(np.max(np.abs(pt_logits - ort_logits)))
    if not np.allclose(pt_logits, ort_logits, atol=atol):
        raise AssertionError(
            f"PyTorch vs ONNX Runtime mismatch: max_diff={max_diff:.2e} > atol={atol:.2e}"
        )
    return max_diff


def generate_parity_fixtures(
    onnx_path: Path,
    num_cases: int = 24,
    seed: int = 2026,
) -> list[dict[str, Any]]:
    """Generate diverse game states + expected obs/mask/probs for TS parity tests."""
    session = ort.InferenceSession(
        str(onnx_path),
        providers=["CPUExecutionProvider"],
    )
    width = session.get_inputs()[0].shape[1]
    if width not in (OBS_SIZE, VOID_OBS_SIZE, COUNT_OBS_SIZE, HISTORY_OBS_SIZE):
        raise ValueError(f"Unsupported feature count: {width}")
    rng = random.Random(seed)
    fixtures: list[dict[str, Any]] = []

    hand_sizes = (1, 2, 3, 5, 7, 10)
    while len(fixtures) < num_cases:
        hand_size = rng.choice(hand_sizes)
        dealer = rng.randrange(4)
        rnd = OhHellRound(hand_size=hand_size, dealer=dealer, rng=rng)

        # Advance a random number of turns so we capture bidding, trick-1 lead,
        # mid-trick following, trump broken, and late-round states.
        total_turns = 4 + 4 * hand_size
        target_turn = rng.randrange(total_turns)

        for _ in range(target_turn):
            if rnd.phase == Phase.ROUND_OVER:
                break
            mask = encode_action_mask(rnd)
            legal = np.flatnonzero(mask)
            apply_action(rnd, int(legal[rng.randrange(len(legal))]))

        if rnd.phase == Phase.ROUND_OVER:
            continue

        seat = rnd.current_player
        assert seat is not None
        obs = encode_observation(rnd, seat=seat, include_voids=width >= VOID_OBS_SIZE, include_counts=width == COUNT_OBS_SIZE, include_history=width == HISTORY_OBS_SIZE)
        mask = encode_action_mask(rnd, seat=seat)
        (logits_batch,) = session.run(["logits"], {"obs": obs[None, :]})
        logits = logits_batch[0]
        probs = masked_softmax(logits, mask)

        fixtures.append(
            {
                "id": len(fixtures),
                "state": {
                    "handSize": rnd.hand_size,
                    "dealer": rnd.dealer,
                    "trumpCard": rnd.trump_card,
                    "trumpSuit": int(rnd.trump_suit),
                    "phase": rnd.phase.value,
                    "currentPlayer": seat,
                    "hands": [list(h) for h in rnd.hands],
                    "bids": list(rnd.bids),
                    "tricksWon": list(rnd.tricks_won),
                    "trumpBroken": rnd.trump_broken,
                    "leadSuit": int(rnd.lead_suit) if rnd.lead_suit is not None else None,
                    "currentTrick": [[p, c] for p, c in rnd.current_trick],
                    "playedCards": list(rnd.played_cards),
                    "completedTricks": [
                        dict(leader=t.leader, plays=t.plays, leadSuit=int(t.lead_suit), winner=t.winner)
                        for t in rnd.completed_tricks
                    ],
                },
                "expectedObs": [round(float(x), 6) for x in obs],
                "expectedMask": [bool(x) for x in mask],
                "expectedProbs": [round(float(x), 6) for x in probs],
                "expectedBestAction": int(np.argmax(probs)),
            }
        )

    return fixtures


def export_checkpoint(
    checkpoint_path: Path,
    output_path: Path,
    fixtures_path: Optional[Path] = None,
) -> tuple[float, int]:
    """Load an SB3 checkpoint, export ONNX, verify parity, and optionally write fixtures."""
    model = MaskablePPO.load(str(checkpoint_path), device="cpu")
    actor = extract_actor_net(model, clone=True)

    export_actor_to_onnx(actor, output_path)
    max_diff = verify_onnx_parity(actor, output_path)
    size_bytes = output_path.stat().st_size

    if fixtures_path is not None:
        fixtures = generate_parity_fixtures(output_path)
        fixtures_path.parent.mkdir(parents=True, exist_ok=True)
        fixtures_path.write_text(json.dumps(fixtures, indent=2))

    return max_diff, size_bytes


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export Oh Hell MaskablePPO checkpoint to ONNX")
    parser.add_argument(
        "--checkpoint",
        type=Path,
        default=Path("ml/checkpoints/oh_hell_v1.zip"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("ml/checkpoints/oh_hell_v1.onnx"),
    )
    parser.add_argument(
        "--fixtures",
        type=Path,
        default=None,
        help="Optional path to write cross-language JSON parity fixtures",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    max_diff, size_bytes = export_checkpoint(
        checkpoint_path=args.checkpoint,
        output_path=args.output,
        fixtures_path=args.fixtures,
    )
    print(
        f"Exported {args.output} ({size_bytes / 1024:.1f} KB) | "
        f"PyTorch vs ONNX max abs diff = {max_diff:.2e}"
    )
    if args.fixtures is not None:
        print(f"Wrote cross-language parity fixtures to {args.fixtures}")


if __name__ == "__main__":
    main()
