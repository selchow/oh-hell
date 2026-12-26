import random
from types import SimpleNamespace

import numpy as np
import pytest

from oh_hell import OhHellRound, Phase
from oh_hell.encoding import HISTORY_OBS_SIZE, VOID_OBS_SIZE, card_to_canon, encode_observation
from oh_hell.evaluation import OnnxAgent, perspective


def test_public_history_tracks_only_completed_opponent_cards():
    rng = random.Random(1234)
    suits, seats = set(), set()
    masked = OnnxAgent(SimpleNamespace(width=HISTORY_OBS_SIZE), hide_history=True)
    for i in range(40):
        rnd = OhHellRound(hand_size=i % 10 + 1, dealer=i % 4, rng=rng)
        suits.add(rnd.trump_suit)
        completed = []
        while rnd.phase != Phase.ROUND_OVER:
            seat = rnd.current_player
            seats.add(seat)
            view = perspective(rnd)
            obs = encode_observation(rnd, include_history=True)
            assert obs.shape == (631,)
            np.testing.assert_array_equal(obs, encode_observation(view, include_history=True))
            np.testing.assert_array_equal(obs[:VOID_OBS_SIZE], encode_observation(view, include_voids=True))
            expected = np.zeros((3, 52))
            for player, card in completed:
                if seat != player:
                    expected[(player-seat) % 4 - 1, card_to_canon(card, rnd.trump_suit)] = 1
            np.testing.assert_array_equal(obs[VOID_OBS_SIZE:], expected.ravel())
            hidden = masked.observation(view)
            np.testing.assert_array_equal(obs[:VOID_OBS_SIZE], hidden[:VOID_OBS_SIZE])
            assert not hidden[VOID_OBS_SIZE:].any()
            if rnd.phase == Phase.BIDDING:
                rnd.place_bid(rng.choice(rnd.legal_bids()))
            else:
                move = rng.choice(rnd.legal_cards())
                if len(rnd.current_trick) == 3:
                    completed.extend([*rnd.current_trick, (seat, move)])
                rnd.play_card(move)
    assert len(seats) == len(suits) == 4


def test_history_settings_and_controls():
    from train import parse_args
    import train_history as study

    with pytest.raises(SystemExit):
        parse_args(["--include-counts", "--include-history"])
    with pytest.raises(ValueError):
        OnnxAgent(SimpleNamespace(width=VOID_OBS_SIZE), hide_history=True)
    original = study.control.plan()
    for seed in study.SEEDS:
        a = parse_args(original[f"workers4-{seed}"])
        b = parse_args(study.plan()[str(seed)])
        assert a.save_path != b.save_path
        assert vars(b) == dict(vars(a), include_history=True, version="history", save_path=b.save_path)
