# Early entropy and continued training

Seed 42. Entropy coefficient 0.020 → 0.005 in 10M steps. Learning rate 0.0003 → 0.00003 in 20M steps, then held constant. [Training log](train.log). Each lineup uses 1,000 paired matches on seeds 940000–940999. Columns show mean match points and tie-adjusted win share.

| Checkpoint | Three heuristics | Three V2 | Three V3-A 20M | Ace puzzle | Preferred lead | Weight on 7♥ |
|---|---:|---:|---:|---|---|---:|
| Frozen V3-A 20M | 72.66 / 53.45% | 76.79 / 42.20% | 79.55 / 25.05% | A♥ | 5♠ | 2.32e−9% |
| [2M](2M.json) | 64.54 / 36.47% | 67.27 / 25.40% | 68.29 / 11.95% | [AH](2M-puzzles.json) | 5S | 1.7851e-06% |
| [5M](5M.json) | 68.28 / 45.45% | 70.29 / 30.73% | 72.41 / 14.90% | [2S](5M-puzzles.json) | 3C | 1.9039e-06% |
| [10M](10M.json) | 71.69 / 52.23% | 73.55 / 37.30% | 76.89 / 23.38% | [2S](10M-puzzles.json) | 3C | 8.0917e-08% |
| [15M](15M.json) | 73.13 / 53.65% | 76.57 / 42.77% | 78.45 / 25.27% | [AH](15M-puzzles.json) | 5S | 0.02097% |
| [20M](20M.json) | 75.38 / 60.23% | 77.73 / 47.28% | 80.33 / 32.13% | [2S](20M-puzzles.json) | 7H | 98.562% |
| [30M](30M.json) | 76.01 / 62.93% | 78.64 / 49.15% | 81.70 / 33.43% | [2S](30M-puzzles.json) | 7H | 99.885% |
| [40M](40M.json) | 75.64 / 62.60% | 79.66 / 51.02% | 82.53 / 34.98% | [2S](40M-puzzles.json) | 7H | 99.929% |
| [50M](50M.json) | 76.64 / 64.30% | 79.98 / 52.10% | 82.66 / 36.37% | [2S](50M-puzzles.json) | 7H | 99.994% |
| [60M](60M.json) | 76.63 / 61.65% | 79.95 / 53.03% | 82.71 / 36.08% | [2S](60M-puzzles.json) | 7H | 99.995% |

Policy weight describes the choice among legal moves. At 60M, forcing 7♥ made the bid on 68.20% of 2,000 sampled deals versus 47.25% with 3♣ and 45.95% with 5♠. All seats then used the same 60M policy. Samples enforce legality without weighting prior choices. The ace puzzle’s 2S is the guaranteed discard.

The 20M comparison with frozen V3-A holds training budget fixed. The 60M comparison with the entropy 20M model tests continuation. A single training seed and two puzzles cannot establish that exploration caused a general strategy change.

[Direct paired comparison](continuation.json) of 60M minus 20M entropy checkpoints. Approximate 95% intervals measure variation across deals.

- heuristic +1.24 match points [+0.33, +2.15]
- v2 +2.22 match points [+1.22, +3.22]
- v3a-20m +2.38 match points [+1.51, +3.25]

## Does the lead change with nearby side cards?

[Variant results](trump-variants.json) from [probe_trump.py](../../probe_trump.py). Keep the 7♥, bids, flip and trick history fixed. Vary the club and spade from 2 through 7, excluding the original 3♣ and 5♠. Neither V3-A nor the 15M entropy checkpoint chose 7♥ on any of these 35 variants. Every tested checkpoint from 20M onward chose it on all 35. At 60M, it had the highest sampled make rate on all 35 (250 deals each, seeds 950000–950034, all seats using 60M after the forced lead). This tests local generalization only. We did not observe which training hands or actions caused the change.
