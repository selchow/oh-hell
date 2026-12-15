# V3-B · Higher and lower card counts

[Protocol](../../EVALUATION.md#v3-b-higher-and-lower-card-counts) · [Seed 43](43.json) · [Seed 44](44.json) · [Seed 45](45.json) · [Seed 46](46.json)

Each pair shares an annealed entropy schedule, a 20M training budget and two 384-unit hidden layers. V3-B adds 104 inputs, changing initialization and adding 79,872 weights. Scores use the same 1,000 deals for all models. Intervals use four paired training-seed differences with three degrees of freedom, conditional on these deals. Treat the small sample cautiously.

## Match points

| Three opponents | V3-A | V3-B | V3-B masked | V3-B minus V3-A [95%] | V3-B minus masked [95%] |
|---|---:|---:|---:|---:|---:|
| v3a-20m | 79.79 | 80.04 | 74.69 | +0.252 [-0.69, +1.19] | +5.350 [+4.14, +6.56] |
| v2 | 77.36 | 77.23 | 72.03 | -0.125 [-1.69, +1.44] | +5.205 [+4.17, +6.24] |
| heuristic | 73.32 | 72.67 | 69.51 | -0.653 [-4.06, +2.76] | +3.158 [+1.69, +4.63] |

## Win shares

| Three opponents | V3-A | V3-B | V3-B masked |
|---|---:|---:|---:|
| v3a-20m | 26.78% | 27.87% | 19.75% |
| v2 | 45.30% | 44.73% | 35.00% |
| heuristic | 55.68% | 54.37% | 47.42% |

Masked means only the 104 extra inputs were set to zero at inference. This tests sensitivity to removing a trained input under an unusual observation. The matched control tests whether adding it improves learning.

## Paired results by seed

| Seed | Δ vs V3-A bots | Δ vs V2 bots | Δ vs heuristic bots | 7♥ puzzle | Ace puzzle | Optimal openings / 2,652 |
|---|---:|---:|---:|---|---|---|
| 43 | +0.367 | -0.088 | -0.309 | 3C → 3C | 2S → AH | 2600 → 2640 |
| 44 | -0.322 | -0.486 | -0.407 | 3C → 5S | AH → AH | 2608 → 2600 |
| 45 | +1.031 | +1.201 | +1.644 | 3C → 7H | 2S → AH | 2596 → 2600 |
| 46 | -0.069 | -1.128 | -3.539 | 7H → 3C | AH → AH | 2612 → 2648 |

Choices and opening-bid counts are V3-A → V3-B. Deltas are match points. For each seed, the opponent labeled V3-A is always the frozen published V3-A 20M policy.

## Saved decisions

The stored 60M model continues after the first action. Positive changes favor V3-B. The 24 selected hands have unusually large effects and are exploratory. The nominated alternative is the challenger to the original 60M choice.

| Seed | Points gained per decision on bank | Nominated choices / 24 |
|---|---:|---:|
| 43 | +0.0093 | 13 → 16 |
| 44 | -0.0333 | 9 → 7 |
| 45 | +0.0938 | 8 → 15 |
| 46 | -0.1396 | 9 → 10 |

Mean bank change with 95% interval over seeds -0.017 [-0.17, +0.14]

## V3-B puzzle choices over training

| Seed | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|
| 43 | 3C / AH | 3C / 2S | 3C / AH | 3C / 2S | 3C / AH |
| 44 | 3C / AH | 3C / AH | 3C / 2S | 3C / AH | 5S / AH |
| 45 | 5S / 2S | 5S / AH | 3C / 2S | 7H / AH | 7H / AH |
| 46 | 3C / 2S | 3C / 2S | 3C / 2S | 5S / 2S | 3C / AH |

Middle trump / ace discard. Only the 20M milestones entered the full tournaments.
