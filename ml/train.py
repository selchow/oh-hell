"""Self-play MaskablePPO training script for Oh Hell.

Examples:
    # Fast 5-card smoke test (~30s on M4 Mac Mini)
    ml/.venv/bin/python ml/train.py --hand-sizes 5 --timesteps 60000

    # Full 1..10 ladder training
    ml/.venv/bin/python ml/train.py --hand-sizes 1 2 3 4 5 6 7 8 9 10 --timesteps 1000000
"""

from __future__ import annotations

import argparse
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import numpy as np
from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker
from stable_baselines3.common.callbacks import BaseCallback

from oh_hell.env import OhHellEnv
from oh_hell.policies import (
    HeuristicPolicy,
    Policy,
    RandomPolicy,
    SB3PolicyWrapper,
    SelfPlayOpponentPool,
)


@dataclass(frozen=True)
class EvalMetrics:
    avg_score: float
    make_rate: float  # 0.0 .. 1.0
    avg_bid: float


def evaluate_policy(
    agent: Policy,
    opponent: Policy,
    hand_sizes: Sequence[int],
    num_rounds: int = 200,
    seed: int = 10_000,
) -> EvalMetrics:
    """Evaluate `agent` over `num_rounds` against 3 copies of `opponent`."""
    env = OhHellEnv(
        hand_sizes=hand_sizes,
        opponent_sampler=lambda _rng: opponent,
        seed=seed,
    )
    rng = random.Random(seed)

    scores: list[int] = []
    made: list[bool] = []
    bids: list[int] = []

    for _ in range(num_rounds):
        obs, _ = env.reset()
        terminated = False
        while not terminated:
            mask = env.action_masks()
            action = agent.act(obs, mask, rng)
            obs, _, terminated, _, info = env.step(action)
        scores.append(int(info["round_score"]))
        made.append(bool(info["made_bid"]))
        bids.append(int(info["bid"]))

    return EvalMetrics(
        avg_score=float(np.mean(scores)),
        make_rate=float(np.mean(made)),
        avg_bid=float(np.mean(bids)),
    )


class SelfPlayAndEvalCallback(BaseCallback):
    """Snapshots weights into the self-play pool and prints readable eval metrics."""

    def __init__(
        self,
        pool: SelfPlayOpponentPool,
        hand_sizes: Sequence[int],
        snapshot_every: int,
        eval_every: int,
        eval_rounds: int,
        start_time: float,
    ) -> None:
        super().__init__()
        self.pool = pool
        self.hand_sizes = tuple(hand_sizes)
        self.snapshot_every = snapshot_every
        self.eval_every = eval_every
        self.eval_rounds = eval_rounds
        self.start_time = start_time
        self._next_snapshot = snapshot_every
        self._next_eval = eval_every
        self._random_opp = RandomPolicy()
        self._heuristic_opp = HeuristicPolicy()

    def _log_eval(self, label: str) -> None:
        det_agent = SB3PolicyWrapper(self.model, deterministic=True)
        vs_rand = evaluate_policy(
            det_agent, self._random_opp, self.hand_sizes, self.eval_rounds, seed=1001
        )
        vs_heur = evaluate_policy(
            det_agent, self._heuristic_opp, self.hand_sizes, self.eval_rounds, seed=2002
        )
        vs_self = evaluate_policy(
            det_agent, det_agent, self.hand_sizes, self.eval_rounds, seed=3003
        )
        elapsed = time.perf_counter() - self.start_time
        print(
            f"{label:>9} | {elapsed:5.1f}s | "
            f"vs Rand: {vs_rand.avg_score:5.2f} ({vs_rand.make_rate * 100:4.1f}%) | "
            f"vs Heur: {vs_heur.avg_score:5.2f} ({vs_heur.make_rate * 100:4.1f}%) | "
            f"Self: {vs_self.avg_score:5.2f} ({vs_self.make_rate * 100:4.1f}%, bid {vs_self.avg_bid:.2f})",
            flush=True,
        )

    def _on_training_start(self) -> None:
        self._log_eval("step 0")

    def _on_step(self) -> bool:
        if self.num_timesteps >= self._next_snapshot:
            self.pool.add_snapshot(self.model)
            self._next_snapshot += self.snapshot_every

        if self.num_timesteps >= self._next_eval:
            self._log_eval(f"{self.num_timesteps // 1000}k")
            self._next_eval += self.eval_every

        return True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train Oh Hell MaskablePPO bot via self-play")
    parser.add_argument(
        "--hand-sizes",
        type=int,
        nargs="+",
        default=[5],
        help="Hand sizes to sample during training (e.g. '5' or '1 2 3 4 5 6 7 8 9 10')",
    )
    parser.add_argument("--timesteps", type=int, default=60_000)
    parser.add_argument("--snapshot-every", type=int, default=15_000)
    parser.add_argument("--eval-every", type=int, default=15_000)
    parser.add_argument("--eval-rounds", type=int, default=200)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--save-path",
        type=Path,
        default=Path("ml/checkpoints/oh_hell_v1.zip"),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    hand_sizes = tuple(args.hand_sizes)
    start_time = time.perf_counter()

    # Print reference baselines first so we know what score to beat!
    heur = HeuristicPolicy()
    rand = RandomPolicy()
    heur_vs_rand = evaluate_policy(heur, rand, hand_sizes, args.eval_rounds, seed=1001)
    heur_vs_heur = evaluate_policy(heur, heur, hand_sizes, args.eval_rounds, seed=2002)

    print(f"=== Oh Hell Self-Play Training (hand_sizes={hand_sizes}, steps={args.timesteps:,}) ===")
    print(
        f"Baseline Heuristic | vs Rand: {heur_vs_rand.avg_score:5.2f} "
        f"({heur_vs_rand.make_rate * 100:4.1f}%) | "
        f"vs Heur: {heur_vs_heur.avg_score:5.2f} ({heur_vs_heur.make_rate * 100:4.1f}%, "
        f"bid {heur_vs_heur.avg_bid:.2f})"
    )
    print("-" * 96, flush=True)

    # Start opponents with HeuristicPolicy/RandomPolicy mix until first self-play snapshot
    pool = SelfPlayOpponentPool(
        max_snapshots=12,
        latest_prob=0.75,
        random_prob=0.05,
        fallback=RandomPolicy(),
    )

    env = ActionMasker(
        OhHellEnv(
            hand_sizes=hand_sizes,
            opponent_sampler=pool.sample_policy,
            seed=args.seed,
        ),
        lambda e: e.action_masks(),
    )

    model = MaskablePPO(
        "MlpPolicy",
        env,
        learning_rate=3e-4,
        n_steps=2048,
        batch_size=256,
        n_epochs=10,
        gamma=0.99,
        gae_lambda=0.95,
        ent_coef=0.01,
        policy_kwargs=dict(net_arch=dict(pi=[256, 256], vf=[256, 256])),
        device="cpu",
        seed=args.seed,
        verbose=0,
    )

    callback = SelfPlayAndEvalCallback(
        pool=pool,
        hand_sizes=hand_sizes,
        snapshot_every=args.snapshot_every,
        eval_every=args.eval_every,
        eval_rounds=args.eval_rounds,
        start_time=start_time,
    )

    model.learn(total_timesteps=args.timesteps, callback=callback)

    args.save_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(args.save_path))
    elapsed = time.perf_counter() - start_time
    print("-" * 96)
    print(f"Saved model to {args.save_path} in {elapsed:.1f}s")


if __name__ == "__main__":
    main()
