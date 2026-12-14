"""Lightweight policies shared by training and evaluation."""

from __future__ import annotations

import random
from typing import Protocol

import numpy as np

from oh_hell.cards import rank_of, suit_of
from oh_hell.encoding import (
    BID_ACTION_OFFSET,
    IDX_PHASE,
    NUM_CARD_ACTIONS,
    SLICE_BIDS,
    SLICE_MY_HAND,
    SLICE_TRICKS_WON,
    bid_to_action,
)


class Policy(Protocol):
    """Any agent that picks a legal action from (obs, action_mask, rng)."""

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int: ...


class RandomPolicy:
    """Uniformly samples among legal actions (sanest bottom-line benchmark)."""

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int:
        legal = np.flatnonzero(action_mask)
        return int(legal[rng.randrange(len(legal))])


class HeuristicPolicy:
    """Simple hand-crafted rule-of-thumb bot used as an evaluation benchmark.

    - Bidding: counts high cards (A, K) and high trumps, capped to legal bids.
    - Playing:
        * If we still need more tricks (`tricks_won < bid`): play our highest
          legal trump if available, else our highest-ranked legal card.
        * If we have already hit or exceeded our bid (`tricks_won >= bid`):
          dump our lowest-ranked non-trump card (or lowest trump if forced).
    """

    def act(
        self,
        obs: np.ndarray,
        action_mask: np.ndarray,
        rng: random.Random,
    ) -> int:
        legal = np.flatnonzero(action_mask)
        is_playing = obs[IDX_PHASE] > 0.5
        # In v2 suit-canonical space, Trump is always canonical suit 0!
        canon_trump_suit = 0

        if not is_playing:
            hand_cards = np.flatnonzero(obs[SLICE_MY_HAND] > 0.5)
            expected_tricks = 0.0
            for card in hand_cards:
                c = int(card)
                s = int(suit_of(c))
                r = rank_of(c)  # 0=2 .. 12=A
                if s == canon_trump_suit:
                    if r >= 10:  # Q, K, A of trump
                        expected_tricks += 0.9
                    elif r >= 7:  # 9, 10, J of trump
                        expected_tricks += 0.55
                    else:
                        expected_tricks += 0.3
                else:
                    if r == 12:  # Ace off-suit
                        expected_tricks += 0.75
                    elif r == 11:  # King off-suit
                        expected_tricks += 0.35

            desired_bid = int(round(expected_tricks))
            legal_bids = [int(a) - BID_ACTION_OFFSET for a in legal]
            chosen_bid = min(legal_bids, key=lambda b: abs(b - desired_bid))
            return bid_to_action(chosen_bid)

        # Trick-taking phase (actions are already canonical card IDs 0..51)
        my_bid = round(float(obs[SLICE_BIDS.start]) * 10.0)
        my_tricks = round(float(obs[SLICE_TRICKS_WON.start]) * 10.0)
        need_tricks = my_tricks < my_bid

        legal_cards = [int(a) for a in legal if a < NUM_CARD_ACTIONS]
        if need_tricks:
            chosen = max(
                legal_cards,
                key=lambda c: (1 if int(suit_of(c)) == canon_trump_suit else 0, rank_of(c)),
            )
        else:
            chosen = min(
                legal_cards,
                key=lambda c: (1 if int(suit_of(c)) == canon_trump_suit else 0, rank_of(c)),
            )
        return chosen
