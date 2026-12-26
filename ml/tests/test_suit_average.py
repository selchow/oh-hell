from itertools import permutations
import random

import numpy as np

from evaluate_suit_average import ACTIONS, OBS, SuitAverage
from oh_hell import OhHellRound, Phase
from oh_hell import encoding as enc


class Session:
    def __init__(self):
        self.weights = np.random.default_rng(7).normal(size=(475, 63))

    def run(self, outputs, inputs):
        return [inputs["obs"] @ self.weights]


def test_all_renamings_and_masked_probabilities():
    from types import SimpleNamespace
    rng = random.Random(64)
    policy = SuitAverage(SimpleNamespace(width=475, session=Session()))
    rnd = OhHellRound(hand_size=10, dealer=2, rng=rng)
    while rnd.phase != Phase.ROUND_OVER:
        obs = enc.encode_observation(rnd, include_voids=True)
        mask = enc.encode_action_mask(rnd)
        p = policy.probabilities(obs, mask)
        assert not p[~mask].any()
        np.testing.assert_allclose(p.sum(), 1)
        for idx, undo in zip(OBS, ACTIONS):
            q = policy.probabilities(obs[idx], mask[np.argsort(undo)])
            np.testing.assert_allclose(q[undo], p, atol=1e-12)
        if rnd.phase == Phase.BIDDING:
            rnd.place_bid(rng.choice(rnd.legal_bids()))
        else:
            rnd.play_card(rng.choice(rnd.legal_cards()))


def test_features_match_renamed_public_deals():
    from oh_hell import card_to_str, parse_card
    from oh_hell.scenarios import replay
    import json
    from pathlib import Path

    cases = json.loads((Path(__file__).parents[1] / "scenarios.json").read_text())
    for case in cases:
        rnd = replay(case)
        obs = enc.encode_observation(rnd, include_voids=True)
        for i, order in enumerate(permutations((1, 2, 3))):
            def rename(card):
                c = enc.card_to_canon(parse_card(card), rnd.trump_suit)
                slot = (0, *order).index(c // 13)
                actual = enc.canon_to_card(13 * slot + c % 13, rnd.trump_suit)
                return card_to_str(actual, unicode_suit=False)

            other = replay(dict(case, hands=[[rename(c) for c in hand] for hand in case["hands"]],
                                plays=[rename(c) for c in case["plays"]]))
            np.testing.assert_array_equal(obs[OBS[i]], enc.encode_observation(other, include_voids=True))
            np.testing.assert_array_equal(enc.encode_action_mask(other)[ACTIONS[i]], enc.encode_action_mask(rnd))
