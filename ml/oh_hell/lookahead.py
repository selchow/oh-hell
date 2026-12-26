"""Public-information card lookahead. Uses the existing legal-world sampler."""
from dataclasses import dataclass
from time import perf_counter

from oh_hell import Phase
from oh_hell.discovery import finish, sampler
from oh_hell.evaluation import perspective


@dataclass
class Continuation:
    seat: int
    player: object
    opponent: object

    def choose(self, view, rng):
        agent = self.player if view.current_player == self.seat else self.opponent
        return agent.choose(view, rng)


def analyze(view, player, opponent, samples, rng):
    """Estimate exact-bid counts on the same sampled hands for each legal move."""
    if view.phase != Phase.PLAYING or samples < 1:
        raise ValueError("Expected a card decision and positive sample count")
    view = perspective(view)
    draw = sampler(view)
    continuation = Continuation(view.current_player, player, opponent)
    wins = dict.fromkeys(view.legal_cards(), 0)
    for _ in range(samples):
        hands = draw(rng)
        for card in wins:
            wins[card] += finish(view, hands, card, continuation, rng)
    return wins


@dataclass
class Lookahead:
    player: object
    opponent: object
    samples: int = 16
    max_cards: int = 3
    searches: int = 0
    changes: int = 0
    seconds: float = 0.

    def choose(self, view, rng):
        preferred = self.player.choose(view, rng)
        seat = view.current_player
        left = len(view.hands[seat])
        if (view.phase != Phase.PLAYING or left > self.max_cards or
                len(view.legal_cards()) < 2 or not 0 <= view.bids[seat]-view.tricks_won[seat] <= left):
            return preferred
        start = perf_counter()
        wins = analyze(view, self.player, self.opponent, self.samples, rng)
        best = max(wins, key=wins.get)
        if wins[preferred] == wins[best]:
            best = preferred
        self.seconds += perf_counter() - start
        self.searches += 1
        self.changes += int(preferred != best)
        return best
