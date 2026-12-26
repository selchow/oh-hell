"""Gymnasium RL environment wrapping `OhHellRound` for MaskablePPO training."""

from __future__ import annotations

import random
from typing import Any, Callable, Optional, Sequence

import gymnasium as gym
import numpy as np
from gymnasium import spaces

from oh_hell.encoding import (
    ACTION_SPACE_SIZE,
    observation_size,
    apply_action,
    encode_action_mask,
    encode_observation,
)
from oh_hell.engine import GameConfig, OhHellRound, Phase
from oh_hell.policies import Policy, RandomPolicy


class OhHellEnv(gym.Env):
    """Single-agent Gymnasium environment for 4-player Oh Hell (one round = one episode).

    On each episode:
    - A hand size is sampled uniformly from `hand_sizes` (e.g. `(5,)` for fast
      validation or `tuple(range(1, 11))` for full ladder training).
    - The learning agent is assigned a random seat `0..3` and dealer `0..3`.
    - The 3 other seats are played automatically by policies sampled from
      `opponent_sampler` (which can be a static baseline or a live self-play
      snapshot pool).
    - Terminal reward at round end is `round_score / 10.0` (so making a bid of
      `b` yields `1.0 + 0.1 * b`, and missing yields `0.0`).
    """

    metadata = {"render_modes": []}

    def __init__(
        self,
        hand_sizes: Sequence[int] = (5,),
        config: Optional[GameConfig] = None,
        opponent_sampler: Optional[Callable[[random.Random], Policy]] = None,
        seed: Optional[int] = None,
        include_voids: bool = False,
        include_counts: bool = False,
        include_history: bool = False,
    ) -> None:
        super().__init__()
        self.include_voids = include_voids or include_counts or include_history
        self.include_counts = include_counts
        self.include_history = include_history
        self.config: GameConfig = config or GameConfig()
        if self.config.num_players != 4:
            raise ValueError("OhHellEnv v1 requires a 4-player GameConfig")

        self.hand_sizes: tuple[int, ...] = tuple(hand_sizes)
        if not self.hand_sizes:
            raise ValueError("hand_sizes must be non-empty")
        for s in self.hand_sizes:
            if not (1 <= s <= self.config.max_hand_size):
                raise ValueError(
                    f"hand_size {s} out of range 1..{self.config.max_hand_size}"
                )

        default_random = RandomPolicy()
        self.opponent_sampler: Callable[[random.Random], Policy] = (
            opponent_sampler or (lambda _rng: default_random)
        )
        self._rng = random.Random(seed)

        self.observation_space = spaces.Box(
            low=-1.0,
            high=1.0,
            shape=(observation_size(include_voids, include_counts, include_history),),
            dtype=np.float32,
        )
        self.action_space = spaces.Discrete(ACTION_SPACE_SIZE)

        self.round: Optional[OhHellRound] = None
        self.agent_seat: int = 0
        self._opponents: dict[int, Policy] = {}

    def action_masks(self) -> np.ndarray:
        """Return the bool[63] mask of legal actions for the learning agent."""
        if self.round is None or self.round.phase == Phase.ROUND_OVER:
            return np.zeros(ACTION_SPACE_SIZE, dtype=bool)
        return encode_action_mask(self.round, seat=self.agent_seat)

    def reset(
        self,
        *,
        seed: Optional[int] = None,
        options: Optional[dict[str, Any]] = None,
    ) -> tuple[np.ndarray, dict[str, Any]]:
        super().reset(seed=seed)
        if seed is not None:
            self._rng.seed(seed)

        hand_size = self._rng.choice(self.hand_sizes)
        if options and "hand_size" in options:
            hand_size = int(options["hand_size"])

        dealer = self._rng.randrange(self.config.num_players)
        self.agent_seat = self._rng.randrange(self.config.num_players)

        self._opponents = {
            seat: self.opponent_sampler(self._rng)
            for seat in range(self.config.num_players)
            if seat != self.agent_seat
        }

        self.round = OhHellRound(
            hand_size=hand_size,
            dealer=dealer,
            config=self.config,
            rng=self._rng,
        )

        # Advance any opponents who act before our agent's first turn (bidding).
        self._advance_opponents()

        obs = encode_observation(self.round, include_voids=self.include_voids, include_counts=self.include_counts, include_history=self.include_history, seat=self.agent_seat)
        info = {
            "hand_size": hand_size,
            "dealer": dealer,
            "agent_seat": self.agent_seat,
        }
        return obs, info

    def step(
        self,
        action: int,
    ) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        self.begin_step(action)
        self._advance_opponents()
        return self.finish_step()

    def begin_step(self, action: int) -> None:
        """Apply the learner move before scheduling any opponents."""
        if self.round is None:
            raise RuntimeError("Call reset() before step()")
        if self.round.phase == Phase.ROUND_OVER:
            raise RuntimeError("Episode is already over; call reset()")
        if self.round.current_player != self.agent_seat:
            raise RuntimeError(
                f"Expected agent_seat {self.agent_seat} to act, "
                f"but current_player is {self.round.current_player}"
            )

        # 1. Apply the learning agent's chosen action.
        apply_action(self.round, int(action))

    def finish_step(self) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        """Read the next learner position or terminal outcome."""
        assert self.round is not None
        assert self.round.phase == Phase.ROUND_OVER or self.round.current_player == self.agent_seat
        obs = encode_observation(self.round, include_voids=self.include_voids, include_counts=self.include_counts, include_history=self.include_history, seat=self.agent_seat)
        terminated = self.round.phase == Phase.ROUND_OVER
        reward = 0.0
        info: dict[str, Any] = {}

        if terminated:
            assert self.round.round_scores is not None
            raw_score = self.round.round_scores[self.agent_seat]
            my_bid = self.round.bids[self.agent_seat]
            my_tricks = self.round.tricks_won[self.agent_seat]
            reward = raw_score / 10.0
            info = {
                "round_score": raw_score,
                "made_bid": my_bid == my_tricks,
                "bid": my_bid,
                "tricks_won": my_tricks,
                "hand_size": self.round.hand_size,
            }

        return obs, reward, terminated, False, info

    def _advance_opponents(self, pending=None) -> None:
        """Stop at the learner, terminal state or one queued snapshot decision."""
        assert self.round is not None
        while (
            self.round.phase != Phase.ROUND_OVER
            and self.round.current_player != self.agent_seat
        ):
            seat = self.round.current_player
            assert seat is not None
            opponent = self._opponents[seat]
            opp_mask = encode_action_mask(self.round, seat=seat)
            # Only snapshot policies opt in. Other policies may use their
            # observation or maintain state even on a forced turn.
            forced = getattr(opponent, "forced_action", None)
            if forced is not None and np.count_nonzero(opp_mask) == 1:
                opp_action = forced(opp_mask)
            else:
                opp_obs = encode_observation(
                    self.round, include_voids=self.include_voids,
                    include_counts=self.include_counts, include_history=self.include_history, seat=seat,
                )
                if pending is not None and hasattr(opponent, "act_batch"):
                    pending.setdefault(opponent, []).append((self, opp_obs, opp_mask))
                    return
                opp_action = opponent.act(opp_obs, opp_mask, self._rng)
            apply_action(self.round, opp_action)
