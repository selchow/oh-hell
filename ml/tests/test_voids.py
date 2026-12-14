"""Regression tests for the public, relative V3-A observation suffix."""
import random

import numpy as np

from oh_hell import OhHellRound, parse_card
from oh_hell.encoding import OBS_SIZE, VOID_OBS_SIZE, encode_observation, opponent_voids
from oh_hell.evaluation import perspective
from oh_hell.env import OhHellEnv


def test_public_history_and_rotation():
    # Hearts trump. Seat 3 leads clubs, seat 0 trumps, seat 1 discards.
    rnd = OhHellRound.from_deal(
        [[parse_card(c) for c in h] for h in
         (["7H", "9H"], ["5D", "3S"], ["3C", "2D"], ["AC", "AH"])],
        parse_card("2H"), dealer=2,
    )
    for _ in range(4):
        rnd.place_bid(1)
    assert not opponent_voids(rnd, 3).any()
    for card in ("AC", "7H", "5D"):
        rnd.play_card(parse_card(card))
    # Clubs are canonical suit 2. Relative to seat 2, seats 0 and 1 are across/right.
    expected = np.zeros((3, 4))
    expected[1:, 2] = 1
    np.testing.assert_array_equal(opponent_voids(rnd, 2), expected)
    public = perspective(rnd)
    obs = encode_observation(public, include_voids=True)
    assert len(obs) == VOID_OBS_SIZE == 475
    np.testing.assert_array_equal(obs[:OBS_SIZE], encode_observation(rnd))
    np.testing.assert_array_equal(obs[OBS_SIZE:], expected.ravel())
    np.testing.assert_array_equal(obs, encode_observation(rnd, include_voids=True))
    rnd.play_card(parse_card("3C"))
    assert rnd.current_player == 0
    expected.fill(0)
    expected[0, 2] = 1  # Own void excluded. Seat 1 is now left.
    np.testing.assert_array_equal(opponent_voids(rnd, 0), expected)
    rnd.play_card(parse_card("9H"))
    rnd.play_card(parse_card("3S"))
    expected[0, 0] = 1  # Trump void and earlier club void both persist.
    np.testing.assert_array_equal(opponent_voids(rnd, 0), expected)


def test_self_play_and_reset():
    seen = []

    class Recorder:
        def act(self, obs, mask, rng):
            assert obs.shape == (475,)
            seen.append(obs)
            return int(np.flatnonzero(mask)[0])

    env = OhHellEnv(hand_sizes=(10,), opponent_sampler=lambda _: Recorder(),
                    include_voids=True, seed=31)
    rng = random.Random(31)
    for _ in range(3):
        obs, _ = env.reset()
        assert not obs[OBS_SIZE:].any()
        done = False
        while not done:
            action = int(rng.choice(np.flatnonzero(env.action_masks())))
            obs, _, done, _, _ = env.step(action)
            assert env.observation_space.contains(obs)
    assert any(obs[OBS_SIZE:].any() for obs in seen)


def test_ablation_only_hides_the_suffix():
    from types import SimpleNamespace
    from oh_hell.evaluation import OnnxAgent

    policy = SimpleNamespace(width=VOID_OBS_SIZE)
    rnd = OhHellRound.from_deal([[0], [13], [26], [39]], 40, dealer=3)
    for _ in range(4):
        rnd.place_bid(0)
    rnd.play_card(0)
    rnd.play_card(13)
    view = perspective(rnd)
    full = OnnxAgent(policy).observation(view)
    blind = OnnxAgent(policy, hide_voids=True).observation(view)
    assert full[OBS_SIZE:].sum() == 1
    assert not blind[OBS_SIZE:].any()
    np.testing.assert_array_equal(full[:OBS_SIZE], blind[:OBS_SIZE])
