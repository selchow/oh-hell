"""Pure, headless Oh Hell game engine following RULES.md (v1).

Design goals:
- Zero external dependencies (standard library only).
- Deterministic when given a `random.Random(seed)` instance.
- Strict move validation so bugs in an RL wrapper or UI fail loudly.
- Modular `GameConfig` so future toggles (dealer hook, break-trump toggle,
  variable player counts, custom ladders) slot in cleanly without rewrites.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from enum import Enum
from typing import Optional, Sequence

from oh_hell.cards import NUM_CARDS, Suit, card_to_str, full_deck, rank_of, suit_of

DEFAULT_LADDER: tuple[int, ...] = tuple(range(10, 0, -1))  # 10 -> 1


class Phase(str, Enum):
    BIDDING = "bidding"
    PLAYING = "playing"
    ROUND_OVER = "round_over"


@dataclass(frozen=True)
class GameConfig:
    """Ruleset configuration. Defaults match the official v1 rules in RULES.md."""

    num_players: int = 4
    max_hand_size: int = 10
    must_break_trump: bool = True
    dealer_hook: bool = False
    ladder: tuple[int, ...] = DEFAULT_LADDER

    def __post_init__(self) -> None:
        if self.num_players < 2:
            raise ValueError(f"num_players must be >= 2, got {self.num_players}")
        if self.max_hand_size < 1:
            raise ValueError(f"max_hand_size must be >= 1, got {self.max_hand_size}")
        if self.num_players * self.max_hand_size >= NUM_CARDS:
            raise ValueError(
                f"{self.num_players} players * {self.max_hand_size} cards leaves no "
                f"card to flip for trump (deck has {NUM_CARDS} cards)."
            )
        if not self.ladder:
            raise ValueError("ladder must contain at least one round")
        for size in self.ladder:
            if not (1 <= size <= self.max_hand_size):
                raise ValueError(
                    f"Ladder hand size {size} out of range 1..{self.max_hand_size}"
                )


@dataclass(frozen=True)
class CompletedTrick:
    """Immutable record of a finished trick."""

    leader: int
    plays: tuple[tuple[int, int], ...]  # ((player_seat, card_id), ...)
    lead_suit: Suit
    winner: int


def score_bid(bid: int, tricks_won: int) -> int:
    """Compute a player's v1 round score: `10 + bid` on exact match, else `0`."""
    return (10 + bid) if tricks_won == bid else 0


class OhHellRound:
    """State machine for a single round of Oh Hell (dealing -> bidding -> tricks -> scoring)."""

    def __init__(
        self,
        hand_size: int,
        dealer: int = 0,
        config: Optional[GameConfig] = None,
        rng: Optional[random.Random] = None,
    ) -> None:
        cfg = config or GameConfig()
        if not (1 <= hand_size <= cfg.max_hand_size):
            raise ValueError(
                f"hand_size {hand_size} out of range 1..{cfg.max_hand_size}"
            )
        if not (0 <= dealer < cfg.num_players):
            raise ValueError(f"dealer {dealer} out of range 0..{cfg.num_players - 1}")

        rng = rng or random.Random()
        deck = full_deck()
        rng.shuffle(deck)

        hands: list[list[int]] = []
        offset = 0
        for _ in range(cfg.num_players):
            hands.append(sorted(deck[offset : offset + hand_size]))
            offset += hand_size

        trump_card = deck[offset]
        self._init_state(
            hands=hands,
            trump_card=trump_card,
            dealer=dealer,
            config=cfg,
        )

    @classmethod
    def from_deal(
        cls,
        hands: Sequence[Sequence[int]],
        trump_card: int,
        dealer: int = 0,
        config: Optional[GameConfig] = None,
    ) -> OhHellRound:
        """Construct a round with an explicit deal (ideal for deterministic unit tests)."""
        cfg = config or GameConfig()
        if len(hands) != cfg.num_players:
            raise ValueError(
                f"Expected {cfg.num_players} hands, got {len(hands)}"
            )
        if not (0 <= dealer < cfg.num_players):
            raise ValueError(f"dealer {dealer} out of range 0..{cfg.num_players - 1}")

        hand_sizes = {len(h) for h in hands}
        if len(hand_sizes) != 1:
            raise ValueError(f"All players must have equal hand sizes, got {hand_sizes}")

        hand_size = next(iter(hand_sizes))
        if not (1 <= hand_size <= cfg.max_hand_size):
            raise ValueError(
                f"hand_size {hand_size} out of range 1..{cfg.max_hand_size}"
            )

        if not (0 <= trump_card < NUM_CARDS):
            raise ValueError(f"Invalid trump_card {trump_card}")

        seen: set[int] = {trump_card}
        copied_hands: list[list[int]] = []
        for h in hands:
            for card in h:
                if not (0 <= card < NUM_CARDS):
                    raise ValueError(f"Invalid card ID {card}")
                if card in seen:
                    raise ValueError(
                        f"Duplicate card {card_to_str(card)} ({card}) in deal"
                    )
                seen.add(card)
            copied_hands.append(sorted(h))

        instance = cls.__new__(cls)
        instance._init_state(
            hands=copied_hands,
            trump_card=trump_card,
            dealer=dealer,
            config=cfg,
        )
        return instance

    def _init_state(
        self,
        hands: list[list[int]],
        trump_card: int,
        dealer: int,
        config: GameConfig,
    ) -> None:
        self.config: GameConfig = config
        self.num_players: int = config.num_players
        self.hand_size: int = len(hands[0])
        self.dealer: int = dealer
        self.trump_card: int = trump_card
        self.trump_suit: Suit = suit_of(trump_card)

        self.phase: Phase = Phase.BIDDING
        first_actor = (dealer + 1) % self.num_players
        self.current_player: Optional[int] = first_actor

        self.hands: list[list[int]] = hands
        self.bids: list[Optional[int]] = [None] * self.num_players
        self.tricks_won: list[int] = [0] * self.num_players
        self.trump_broken: bool = False

        self.trick_leader: int = first_actor
        self.current_trick: list[tuple[int, int]] = []
        self.lead_suit: Optional[Suit] = None

        # Cards from *completed* tricks (separate from `current_trick` so the RL
        # observation encoder can read both directly without double-counting).
        self.played_cards: list[int] = []
        self.completed_tricks: list[CompletedTrick] = []
        self.round_scores: Optional[list[int]] = None

    # ------------------------------------------------------------------
    # Legal action queries
    # ------------------------------------------------------------------

    def legal_bids(self, player: Optional[int] = None) -> list[int]:
        """Return all legal bid integers for `player` (defaults to `current_player`)."""
        if self.phase != Phase.BIDDING:
            return []

        seat = self.current_player if player is None else player
        if seat != self.current_player:
            return []

        bids = list(range(self.hand_size + 1))

        # Optional future toggle ("Screw the Dealer" / hook): disabled in v1.
        if self.config.dealer_hook and seat == self.dealer:
            other_sum = sum(b for b in self.bids if b is not None)
            forbidden = self.hand_size - other_sum
            if 0 <= forbidden <= self.hand_size:
                bids.remove(forbidden)

        return bids

    def legal_cards(self, player: Optional[int] = None) -> list[int]:
        """Return all legal card IDs for `player` (defaults to `current_player`)."""
        if self.phase != Phase.PLAYING:
            return []

        seat = self.current_player if player is None else player
        if seat != self.current_player:
            return []

        hand = self.hands[seat]

        # Case 1: Following an existing trick -> must follow led suit if able.
        if self.lead_suit is not None:
            matching = [c for c in hand if suit_of(c) == self.lead_suit]
            return matching if matching else list(hand)

        # Case 2: Leading a new trick -> enforce "must break trump" if enabled.
        if self.config.must_break_trump and not self.trump_broken:
            non_trump = [c for c in hand if suit_of(c) != self.trump_suit]
            # If the player's entire remaining hand is trump, they may lead trump.
            return non_trump if non_trump else list(hand)

        return list(hand)

    # ------------------------------------------------------------------
    # State transitions
    # ------------------------------------------------------------------

    def place_bid(self, bid: int) -> None:
        """Record the active player's bid and advance turn (or start Trick 1)."""
        if self.phase != Phase.BIDDING or self.current_player is None:
            raise ValueError(f"Cannot place bid during phase {self.phase.value!r}")

        allowed = self.legal_bids()
        if bid not in allowed:
            raise ValueError(
                f"Illegal bid {bid} for player {self.current_player}; "
                f"legal bids are {allowed}"
            )

        self.bids[self.current_player] = bid

        if all(b is not None for b in self.bids):
            self.phase = Phase.PLAYING
            self.trick_leader = (self.dealer + 1) % self.num_players
            self.current_player = self.trick_leader
        else:
            self.current_player = (self.current_player + 1) % self.num_players

    def play_card(self, card: int) -> Optional[int]:
        """Play a card for the active player.

        Returns the trick winner's seat ID if this card completed a trick,
        otherwise `None`.
        """
        if self.phase != Phase.PLAYING or self.current_player is None:
            raise ValueError(f"Cannot play card during phase {self.phase.value!r}")

        allowed = self.legal_cards()
        if card not in allowed:
            allowed_str = [card_to_str(c) for c in allowed]
            raise ValueError(
                f"Illegal card {card_to_str(card)} ({card}) for player "
                f"{self.current_player}; legal cards are {allowed_str}"
            )

        seat = self.current_player
        self.hands[seat].remove(card)

        card_suit = suit_of(card)
        if self.lead_suit is None:
            self.lead_suit = card_suit

        if card_suit == self.trump_suit:
            self.trump_broken = True

        self.current_trick.append((seat, card))

        # Trick still in progress -> pass turn clockwise.
        if len(self.current_trick) < self.num_players:
            self.current_player = (seat + 1) % self.num_players
            return None

        # Trick complete -> determine winner and update state.
        winner = self._determine_trick_winner()
        self.tricks_won[winner] += 1

        trick_record = CompletedTrick(
            leader=self.trick_leader,
            plays=tuple(self.current_trick),
            lead_suit=self.lead_suit,
            winner=winner,
        )
        self.completed_tricks.append(trick_record)
        self.played_cards.extend(c for _, c in self.current_trick)
        self.current_trick = []
        self.lead_suit = None

        if len(self.completed_tricks) == self.hand_size:
            self.phase = Phase.ROUND_OVER
            self.current_player = None
            self.round_scores = [
                score_bid(bid, won)
                for bid, won in zip(self.bids, self.tricks_won)
                if bid is not None
            ]
        else:
            self.trick_leader = winner
            self.current_player = winner

        return winner

    def _determine_trick_winner(self) -> int:
        assert self.lead_suit is not None
        assert len(self.current_trick) == self.num_players

        trump_plays = [
            (seat, card)
            for seat, card in self.current_trick
            if suit_of(card) == self.trump_suit
        ]
        contenders = (
            trump_plays
            if trump_plays
            else [
                (seat, card)
                for seat, card in self.current_trick
                if suit_of(card) == self.lead_suit
            ]
        )
        winner_seat, _ = max(contenders, key=lambda item: rank_of(item[1]))
        return winner_seat


class OhHellMatch:
    """Full multi-round match across a ladder (default: 10 -> 1) with rotating dealer."""

    def __init__(
        self,
        config: Optional[GameConfig] = None,
        starting_dealer: Optional[int] = None,
        rng: Optional[random.Random] = None,
    ) -> None:
        self.config: GameConfig = config or GameConfig()
        self.rng: random.Random = rng or random.Random()

        if starting_dealer is None:
            self.dealer: int = self.rng.randrange(self.config.num_players)
        else:
            if not (0 <= starting_dealer < self.config.num_players):
                raise ValueError(
                    f"starting_dealer {starting_dealer} out of range "
                    f"0..{self.config.num_players - 1}"
                )
            self.dealer = starting_dealer

        self.total_scores: list[int] = [0] * self.config.num_players
        self.round_index: int = 0
        self.completed_rounds: list[OhHellRound] = []
        self.is_over: bool = False
        self.current_round: Optional[OhHellRound] = self._deal_round(
            hand_size=self.config.ladder[0],
            dealer=self.dealer,
        )

    def _deal_round(self, hand_size: int, dealer: int) -> OhHellRound:
        return OhHellRound(
            hand_size=hand_size,
            dealer=dealer,
            config=self.config,
            rng=self.rng,
        )

    def advance_round(self) -> Optional[OhHellRound]:
        """Commit the finished round's scores and deal the next round (if any).

        Returns the newly dealt `OhHellRound`, or `None` when the match is over.
        """
        if self.is_over or self.current_round is None:
            raise ValueError("Match is already over")
        if self.current_round.phase != Phase.ROUND_OVER:
            raise ValueError(
                "Cannot advance round before the current round finishes "
                f"(phase is {self.current_round.phase.value!r})"
            )

        assert self.current_round.round_scores is not None
        for seat, pts in enumerate(self.current_round.round_scores):
            self.total_scores[seat] += pts
        self.completed_rounds.append(self.current_round)

        self.round_index += 1
        if self.round_index >= len(self.config.ladder):
            self.is_over = True
            self.current_round = None
            return None

        self.dealer = (self.dealer + 1) % self.config.num_players
        self.current_round = self._deal_round(
            hand_size=self.config.ladder[self.round_index],
            dealer=self.dealer,
        )
        return self.current_round

    def winners(self) -> list[int]:
        """Return the seat ID(s) with the highest score (multiple seats if tied)."""
        if not self.is_over:
            raise ValueError("Match is not over yet")
        top_score = max(self.total_scores)
        return [
            seat for seat, score in enumerate(self.total_scores) if score == top_score
        ]
