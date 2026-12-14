# V2 baseline

See [the protocol](../EVALUATION.md) for commands, sampling assumptions and
how to compare future agents. All results use the checked-in V2 model.

## Can we reproduce the risk of holding a middle trump?

This is a constructed example inspired by a player's observation. In a four-card
round with hearts trump, everyone bids one. The 2♥ is face up. After K♦, 5♦,
4♦, we win with 8♥. We now lead with exactly one trick won.

| Lead | V2 policy weight | Bid made with V2 continuing |
|---|---:|---:|
| 3♣ | 60.6051% | 50.15% |
| 5♠ | 39.3946% | 50.25% |
| 7♥ | 0.00024% | 65.85% |

Forcing 7♥ instead of 3♣ gained 1.73 expected points per round (paired 95%
interval +1.47 to +1.98). With the heuristic playing all subsequent moves,
7♥ also came out ahead, 74.2% versus 31.35%. Each comparison uses the same
2,000 sampled deals for all moves. Earlier bids and plays constrain legality
only. This is evidence for investigating similar positions, not a general rule.

## When is holding the ace safe?

Two cards remain. We bid one and are fourth to play after K♦, 5♦, 4♦. We hold
A♥ and 2♠ with hearts trump. Discarding the two loses this trick and guarantees
the last trick with the ace. V2 gave 97.85% weight to trumping immediately.
That leaves us on lead with the two. If nobody holds a spade or a heart, even
that two wins. Trumping made the bid on 87.1% of samples versus 100% for the
discard. The guarantee follows directly from the rules.

## A small problem with an exact answer

On the one-card opening bid, V2 maximized expected round points in 2,536
of 2,652 positions (95.63%). The heuristic did so in 2,212 (83.41%).
Mean expected points lost per opening were 0.052 and 0.333 respectively.
For example, with 5♣ and a 2♣ flip, the lead wins 54.39% of the time.
V2 bids zero, giving up 1.42 expected points. These positions have no
prior bids and all four players are forced to play their only card.

[Scenario data](scenarios.json) includes policy weights, choices and paired estimates.

## Full matches

[The tournament](v2.json) used 1,000 shared seeds for each row, 4,000 full
matches in total. Wins split credit for ties.

| Player | Other three seats | Mean score | Win share | Exact bids |
|---|---|---:|---:|---:|
| Heuristic | Heuristic | 55.13 | 24.13% | 51.18% |
| V2 | Heuristic | 65.68 | 42.10% | 59.76% |
| Heuristic | V2 | 57.14 | 12.52% | 52.96% |
| V2 | V2 | 66.11 | 24.60% | 60.29% |

Replacing the heuristic with V2 gained 10.55 points against heuristic
opponents (paired 95% interval +9.34 to +11.76) and 8.98 points against V2
(+7.81 to +10.14). V2 scored higher at every hand size in both samples.
In self-play it took too many tricks in 25.71% of rounds and too few in
14.00%. Separate bidding from play before attributing that difference to
either weakness.
