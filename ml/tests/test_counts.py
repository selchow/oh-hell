import json
import random
from pathlib import Path

import numpy as np

from oh_hell import OhHellRound, Phase, parse_card, suit_of, full_deck
from oh_hell.encoding import (VOID_OBS_SIZE, COUNT_OBS_SIZE, SLICE_HIGHER, SLICE_LOWER,
                              encode_observation, card_to_canon)
from oh_hell.evaluation import perspective, OnnxAgent
from oh_hell.scenarios import replay


def test_unseen_prefix_rotation_and_no_hidden_information():
    rng = random.Random(370)
    trumps = set()
    for i in range(50):
        rnd = OhHellRound(hand_size=i%10+1, dealer=i%4, rng=rng)
        trumps.add(rnd.trump_suit)
        while rnd.phase != Phase.ROUND_OVER:
            view = perspective(rnd)
            obs = encode_observation(rnd, include_counts=True)
            assert obs.shape == (COUNT_OBS_SIZE,) == (579,)
            assert np.array_equal(obs, encode_observation(view, include_counts=True))
            assert np.array_equal(obs[:VOID_OBS_SIZE], encode_observation(view, include_voids=True))
            hand = rnd.hands[rnd.current_player]
            unseen = set(full_deck()) - set(hand) - set(rnd.played_cards) - {rnd.trump_card}
            unseen.difference_update(c for _, c in rnd.current_trick)
            counts = np.zeros((2,52), dtype=np.float32)
            for c in hand:
                same = [x for x in unseen if suit_of(x) == suit_of(c)]
                idx = card_to_canon(c, rnd.trump_suit)
                counts[0,idx] = sum(x>c for x in same)/12
                counts[1,idx] = sum(x<c for x in same)/12
            assert np.array_equal(counts.ravel(), obs[VOID_OBS_SIZE:])
            if rnd.phase == Phase.BIDDING:
                rnd.place_bid(rng.choice(rnd.legal_bids()))
            else:
                rnd.play_card(rng.choice(rnd.legal_cards()))
    assert len(trumps) == 4


def test_middle_trump():
    case = json.loads((Path(__file__).parents[1]/"scenarios.json").read_text())[-1]
    view = perspective(replay(case))
    idx = card_to_canon(parse_card("7H"), view.trump_suit)
    obs = encode_observation(view, include_counts=True)
    assert obs[SLICE_HIGHER][idx] == np.float32(6/12)
    assert obs[SLICE_LOWER][idx] == np.float32(4/12)


def test_masking_counts_preserves_prefix():
    from types import SimpleNamespace

    view = perspective(replay(json.loads((Path(__file__).parents[1]/"scenarios.json").read_text())[-1]))
    masked = OnnxAgent(SimpleNamespace(width=COUNT_OBS_SIZE), hide_counts=True).observation(view)
    assert np.array_equal(masked[:VOID_OBS_SIZE], encode_observation(view, include_voids=True))
    assert not masked[VOID_OBS_SIZE:].any()


def test_count_training_uses_matching_schedule_and_distinct_path():
    from train import parse_args
    from train_counts import command

    args = parse_args(command(43))
    assert args.include_counts and args.include_voids and args.version == "v3b"
    assert args.timesteps == args.milestones[-1] == 20_000_000
    assert args.net_width == 384 and args.net_depth == 2 and args.seed == 43
    assert args.entropy_decay_steps == 10_000_000
    assert args.initial_entropy == 0.02 and args.ent_coef == 0.005
    assert args.save_path == Path("checkpoints/v3b/43/model.zip")
