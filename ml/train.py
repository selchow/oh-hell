"""Self-play MaskablePPO training script for Oh Hell (V2 or V3-A).

Examples:
    # V3-A, same training budget, plus public opponent voids
    ml/.venv/bin/python ml/train.py --include-voids

    # Fast 5-card smoke test
    ml/.venv/bin/python ml/train.py --hand-sizes 5 --timesteps 100000

    # Full 1..10 ladder v2 training (~6 min on M4 Mac Mini)
    ml/.venv/bin/python ml/train.py --timesteps 2000000 --save-path ml/checkpoints/oh_hell_v2.zip
"""

from __future__ import annotations

import argparse
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Sequence

import numpy as np
import torch
from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.vec_env import DummyVecEnv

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


def linear_schedule(initial_lr: float, final_lr: float, decay_fraction: float = 1.0) -> Callable[[float], float]:
    """SB3 learning-rate schedule: `progress_remaining` goes linearly from 1.0 -> 0.0."""

    def schedule(progress_remaining: float) -> float:
        remaining = max(0.0, 1.0 - (1.0 - progress_remaining) / decay_fraction)
        return final_lr + remaining * (initial_lr - final_lr)

    return schedule


def evaluate_policy(
    agent: Policy,
    opponent: Policy,
    hand_sizes: Sequence[int],
    num_rounds: int = 400,
    seed: int = 10_000,
    include_voids: bool = False,
    include_counts: bool = False,
) -> EvalMetrics:
    """Evaluate `agent` over `num_rounds` against 3 copies of `opponent`."""
    env = OhHellEnv(
        hand_sizes=hand_sizes,
        include_voids=include_voids,
        include_counts=include_counts,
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
    """Snapshots weights into the self-play pool, logs eval metrics, and tracks best model."""

    def __init__(
        self,
        pool: SelfPlayOpponentPool,
        hand_sizes: Sequence[int],
        snapshot_every: int,
        eval_every: int,
        eval_rounds: int,
        start_time: float,
        best_save_path: Path,
        include_voids: bool,
        milestones: dict[int, Path] | None = None,
        include_counts: bool = False,
        entropy_schedule: Callable[[int], float] | None = None,
    ) -> None:
        super().__init__()
        self.include_voids = include_voids
        self.include_counts = include_counts
        self.entropy_schedule = entropy_schedule
        self.milestones = dict(milestones or {})
        self.pool = pool
        self.hand_sizes = tuple(hand_sizes)
        self.snapshot_every = snapshot_every
        self.eval_every = eval_every
        self.eval_rounds = eval_rounds
        self.start_time = start_time
        self.best_save_path = best_save_path
        self.best_score = -1.0
        self._next_snapshot = snapshot_every
        self._next_eval = eval_every
        self._random_opp = RandomPolicy()
        self._heuristic_opp = HeuristicPolicy()

    def _log_eval(self, label: str, save_if_best: bool = True) -> None:
        det_agent = SB3PolicyWrapper(self.model, deterministic=True, clone=False)
        vs_rand = evaluate_policy(
            det_agent, self._random_opp, self.hand_sizes, self.eval_rounds, seed=1001,
            include_voids=self.include_voids, include_counts=self.include_counts,
        )
        vs_heur = evaluate_policy(
            det_agent, self._heuristic_opp, self.hand_sizes, self.eval_rounds, seed=2002,
            include_voids=self.include_voids, include_counts=self.include_counts,
        )
        vs_self = evaluate_policy(
            det_agent, det_agent, self.hand_sizes, self.eval_rounds, seed=3003,
            include_voids=self.include_voids, include_counts=self.include_counts,
        )
        elapsed = time.perf_counter() - self.start_time
        fps = self.num_timesteps / max(elapsed, 1e-6)

        star = ""
        if save_if_best and vs_heur.avg_score > self.best_score:
            self.best_score = vs_heur.avg_score
            self.best_save_path.parent.mkdir(parents=True, exist_ok=True)
            self.model.save(str(self.best_save_path))
            star = " ★"

        print(
            f"{label:>9} | {elapsed:5.1f}s ({fps:5.0f} sps) | "
            f"vs Rand: {vs_rand.avg_score:5.2f} ({vs_rand.make_rate * 100:4.1f}%) | "
            f"vs Heur: {vs_heur.avg_score:5.2f} ({vs_heur.make_rate * 100:4.1f}%) | "
            f"Self: {vs_self.avg_score:5.2f} ({vs_self.make_rate * 100:4.1f}%, bid {vs_self.avg_bid:.2f}){star}",
            flush=True,
        )

    def _on_training_start(self) -> None:
        self._log_eval("step 0", save_if_best=False)

    def _on_rollout_end(self) -> None:
        # PPO uses ent_coef during the update immediately after this callback.
        if self.entropy_schedule is not None:
            self.model.ent_coef = self.entropy_schedule(self.num_timesteps)

    def _on_step(self) -> bool:
        if self.num_timesteps >= self._next_snapshot:
            self.pool.add_snapshot(self.model)
            self._next_snapshot += self.snapshot_every

        # Save the same policy used for evaluation, before the next PPO update.
        for step in sorted(self.milestones):
            if step > self.num_timesteps:
                break
            path = self.milestones.pop(step)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                self.model.save(out)
            if self.entropy_schedule is not None:
                print(f"Learning rate {self.model.policy.optimizer.param_groups[0]['lr']}, entropy {self.model.ent_coef}")
            print(f"Saved milestone {self.num_timesteps} to {path}", flush=True)

        if self.num_timesteps >= self._next_eval:
            self._log_eval(f"{self.num_timesteps // 1000}k")
            self._next_eval += self.eval_every

        return True


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train Oh Hell MaskablePPO bot via self-play")
    parser.add_argument(
        "--hand-sizes",
        type=int,
        nargs="+",
        default=list(range(1, 11)),
        help="Hand sizes to sample during training (default: 1..10 full ladder)",
    )
    parser.add_argument("--include-voids", action="store_true", help="Train V3-A with public opponent voids")
    parser.add_argument("--include-counts", action="store_true",
                        help="Train V3-B with voids and per-card unseen higher/lower counts")
    parser.add_argument("--timesteps", type=int, default=2_000_000)
    parser.add_argument("--n-envs", type=int, default=8)
    parser.add_argument("--net-width", type=int, default=384)
    parser.add_argument("--net-depth", type=int, default=2, help="Hidden layers per policy/value network")
    parser.add_argument("--ent-coef", type=float, default=0.005)
    parser.add_argument("--initial-entropy", type=float, help="Initial coefficient, annealed to --ent-coef")
    parser.add_argument("--entropy-decay-steps", type=int)
    parser.add_argument("--lr-decay-steps", type=int, help="Hold final learning rate after this step")
    parser.add_argument("--snapshot-every", type=int, default=100_000)
    parser.add_argument("--eval-every", type=int, default=200_000)
    parser.add_argument("--eval-rounds", type=int, default=500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--save-path",
        type=Path,
        default=None,
    )
    parser.add_argument("--milestones", type=int, nargs="+", default=[],
                        help="Keep checkpoints at these training steps (rounded up to a vector step)")
    args = parser.parse_args(argv)
    if args.net_width <= 0 or args.net_depth <= 0:
        parser.error("Network width and depth must be positive")
    if (args.initial_entropy is None) != (args.entropy_decay_steps is None):
        parser.error("Specify both --initial-entropy and --entropy-decay-steps together")
    for steps in (args.entropy_decay_steps, args.lr_decay_steps):
        if steps is not None and not 0 < steps <= args.timesteps:
            parser.error("Decay steps must be positive and within the training budget")
    if any(t <= 0 or t > args.timesteps for t in args.milestones):
        parser.error("Milestones must be positive and within the training budget")
    if args.include_counts:
        args.include_voids = True
    args.version = "v3b" if args.include_counts else ("v3a" if args.include_voids else "v2")
    if args.save_path is None:
        suffix = "" if (args.net_depth, args.net_width) == (2, 384) else f"_{args.net_depth}x{args.net_width}"
        args.save_path = Path(f"ml/checkpoints/oh_hell_{args.version}{suffix}.zip")
    return args


def train(args: argparse.Namespace, model_class=MaskablePPO) -> MaskablePPO:
    # Single-threaded PyTorch avoids OpenMP contention on small MLPs.
    torch.set_num_threads(1)

    milestones = {step: args.save_path.with_name(f"{args.save_path.stem}_{step}.zip")
                  for step in args.milestones}
    if any(path.exists() for path in milestones.values()):
        raise FileExistsError("Choose a new path for milestone checkpoints")
    version = args.version
    hand_sizes = tuple(args.hand_sizes)
    start_time = time.perf_counter()

    heur = HeuristicPolicy()
    rand = RandomPolicy()
    heur_vs_rand = evaluate_policy(heur, rand, hand_sizes, args.eval_rounds, seed=1001)
    heur_vs_heur = evaluate_policy(heur, heur, hand_sizes, args.eval_rounds, seed=2002)

    print(
        f"=== Oh Hell {version} Self-Play Training "
        f"(hand_sizes={hand_sizes}, steps={args.timesteps:,}, net={args.net_width}x{args.net_depth}, envs={args.n_envs}) ==="
    )
    print(
        f"Baseline Heuristic | vs Rand: {heur_vs_rand.avg_score:5.2f} "
        f"({heur_vs_rand.make_rate * 100:4.1f}%) | "
        f"vs Heur: {heur_vs_heur.avg_score:5.2f} ({heur_vs_heur.make_rate * 100:4.1f}%, "
        f"bid {heur_vs_heur.avg_bid:.2f})"
    )
    print("-" * 116, flush=True)

    # 100% pure self-play: starts from RandomPolicy until first snapshot, never trains vs Heuristic!
    pool = SelfPlayOpponentPool(
        max_snapshots=20,
        latest_prob=0.70,
        random_prob=0.05,
        fallback=RandomPolicy(),
    )

    def make_env(rank: int) -> Callable[[], ActionMasker]:
        def _init() -> ActionMasker:
            return ActionMasker(
                OhHellEnv(
                    hand_sizes=hand_sizes,
                    include_voids=args.include_voids, include_counts=args.include_counts,
                    opponent_sampler=pool.sample_policy,
                    seed=args.seed + rank * 101,
                ),
                lambda e: e.action_masks(),
            )

        return _init

    vec_env = DummyVecEnv([make_env(i) for i in range(args.n_envs)])

    # Total transitions per PPO update = n_envs * n_steps (default 8 * 1024 = 8,192)
    n_steps = max(256, 8192 // args.n_envs)

    lr_steps = args.lr_decay_steps or args.timesteps
    entropy_schedule = None
    if args.initial_entropy is not None:
        decay = linear_schedule(args.initial_entropy, args.ent_coef)
        def entropy_schedule(step):
            return decay(1 - step / args.entropy_decay_steps)
        print(f"Entropy {args.initial_entropy} to {args.ent_coef} over {args.entropy_decay_steps} steps")
    print(f"LR decay over {lr_steps} steps")

    model = model_class(
        "MlpPolicy",
        vec_env,
        learning_rate=linear_schedule(3e-4, 3e-5, lr_steps / args.timesteps),
        n_steps=n_steps,
        batch_size=512,
        n_epochs=6,
        gamma=1.0,
        gae_lambda=0.95,
        ent_coef=args.ent_coef,
        policy_kwargs=dict(
            net_arch=dict(
                pi=[args.net_width] * args.net_depth,
                vf=[args.net_width] * args.net_depth,
            )
        ),
        device="cpu",
        seed=args.seed,
        verbose=0,
    )

    best_path = args.save_path.with_name(f"{args.save_path.stem}_best{args.save_path.suffix}")
    callback = SelfPlayAndEvalCallback(
        pool=pool,
        hand_sizes=hand_sizes,
        snapshot_every=args.snapshot_every,
        eval_every=args.eval_every,
        eval_rounds=args.eval_rounds,
        start_time=start_time,
        best_save_path=best_path,
        milestones=milestones,
        entropy_schedule=entropy_schedule,
        include_voids=args.include_voids, include_counts=args.include_counts,
    )

    model.learn(total_timesteps=args.timesteps, callback=callback)

    args.save_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(args.save_path))
    elapsed = time.perf_counter() - start_time
    print("-" * 116)
    print(
        f"Saved final model to {args.save_path} (best vs Heur: {callback.best_score:.2f} at {best_path}) in {elapsed:.1f}s"
    )

    return model


def main() -> None:
    args = parse_args()
    train(args)
    hand_sizes = tuple(args.hand_sizes)
    version = args.version
    heur = HeuristicPolicy()
    best_path = args.save_path.with_name(f"{args.save_path.stem}_best{args.save_path.suffix}")
    # Evaluate the best checkpoint per hand size across the full ladder
    eval_model = MaskablePPO.load(str(best_path if best_path.exists() else args.save_path), device="cpu")
    if len(hand_sizes) > 1:
        det_agent = SB3PolicyWrapper(eval_model, deterministic=True, clone=False)
        print(f"\n=== Per-Hand-Size Breakdown (Best {version} RL Bot vs 3 Heuristic Bots, 300 rounds each) ===")
        rl_total = 0.0
        h_total = 0.0
        for size in hand_sizes:
            rl_m = evaluate_policy(det_agent, heur, (size,), num_rounds=300, seed=5000 + size,
                                   include_voids=args.include_voids, include_counts=args.include_counts)
            h_m = evaluate_policy(heur, heur, (size,), num_rounds=300, seed=5000 + size)
            rl_total += rl_m.avg_score
            h_total += h_m.avg_score
            delta = rl_m.avg_score - h_m.avg_score
            print(
                f"  {size:2d} cards | RL: {rl_m.avg_score:5.2f} ({rl_m.make_rate * 100:4.1f}%, "
                f"bid {rl_m.avg_bid:.2f})  vs  Heuristic: {h_m.avg_score:5.2f} ({h_m.make_rate * 100:4.1f}%)  "
                f"[{delta:+.2f}]"
            )
        print(f"  10-Round Match Expected Total | RL: {rl_total:5.1f} pts  vs  Heuristic: {h_total:5.1f} pts ({rl_total - h_total:+.1f})")


if __name__ == "__main__":
    main()
