# V4 epoch and minibatch interaction

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | e6b512 | 80.24 | 31.27% | 72.02% |
| v3a-20m | e4b512 | 77.36 | 26.17% | 70.00% |
| v3a-20m | e6b256 | 80.70 | 32.17% | 72.34% |
| v3a-20m | e4b256 | 80.02 | 30.52% | 71.91% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | e6b512 | 78.76 | 50.42% | 70.83% |
| v2 | e4b512 | 75.92 | 44.34% | 68.87% |
| v2 | e6b256 | 79.13 | 50.90% | 71.10% |
| v2 | e4b256 | 78.50 | 50.22% | 70.70% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | e6b512 | 77.37 | 65.29% | 69.37% |
| heuristic | e4b512 | 75.27 | 61.34% | 68.13% |
| heuristic | e6b256 | 77.07 | 64.96% | 69.05% |
| heuristic | e4b256 | 77.12 | 64.64% | 69.24% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## E4B256 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | e6b256 | -0.679 [-2.99, +1.63] | -1.65 | -0.43 | -0.65 |
| v3a-20m | e4b512 | +2.659 [-0.25, +5.57] | +4.34 | +1.91 | +1.89 |
| v3a-20m | e6b512 | -0.220 [-2.82, +2.38] | -0.76 | -0.11 | -0.29 |
| v3a-20m | v4 | +4.140 [+1.30, +6.98] | +6.01 | +3.48 | +2.55 |
| v3a-20m | original | +0.292 [-2.62, +3.20] | +1.12 | +0.56 | -0.00 |
| v3a-20m | averaged | -0.955 [-3.73, +1.82] | -1.99 | -0.50 | -0.84 |
| v2 | e6b256 | -0.630 [-2.24, +0.98] | -0.68 | -0.40 | -0.49 |
| v2 | e4b512 | +2.576 [-0.66, +5.81] | +5.88 | +1.83 | +1.86 |
| v2 | e6b512 | -0.261 [-2.71, +2.19] | -0.20 | -0.13 | -0.28 |
| v2 | v4 | +4.311 [+2.07, +6.55] | +9.43 | +3.63 | +2.60 |
| v2 | original | +0.854 [-1.44, +3.15] | +3.11 | +1.04 | +0.32 |
| v2 | averaged | -0.519 [-3.08, +2.04] | +0.48 | -0.14 | -0.60 |
| heuristic | e6b256 | +0.048 [-1.80, +1.89] | -0.33 | +0.20 | -0.12 |
| heuristic | e4b512 | +1.850 [-1.15, +4.85] | +3.30 | +1.11 | +1.30 |
| heuristic | e6b512 | -0.253 [-2.67, +2.16] | -0.65 | -0.13 | -0.30 |
| heuristic | v4 | +2.723 [+0.70, +4.74] | +4.86 | +2.17 | +1.69 |
| heuristic | original | +2.029 [-0.17, +4.23] | +5.41 | +2.04 | +1.26 |
| heuristic | averaged | +0.050 [-2.32, +2.42] | +1.72 | +0.38 | -0.16 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | e6b512 | 77.59 | 28.38% | 69.77% |
| v3a-20m | e4b512 | 75.04 | 23.12% | 68.16% |
| v3a-20m | e6b256 | 77.77 | 27.80% | 69.94% |
| v3a-20m | e4b256 | 77.96 | 28.05% | 70.12% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | e6b512 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | e4b512 | 5S / AH | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | e6b256 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | e4b256 | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | e6b512 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | e4b512 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | e6b256 | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | e4b256 | 7H / AH | 3C / 2S | 3C / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | e6b512 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | e4b512 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | e6b256 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | e4b256 | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / AH |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | e6b512 | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | e4b512 | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
| 58 | e6b256 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | e4b256 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |

## Paired comparisons on fresh deals

[Four epochs](four/README.md) and [six epochs](six/README.md) compare 256 against 512. [Baseline comparison](baseline/README.md) compares four epochs at 256 against six at 512. In each panel A is the first setting. [Contrasts](contrast.json) subtract the six-epoch batch effect from the four-epoch effect across five outside lineups, excluding direct games.

[Interpretation](../../../EXPERIMENT_LOG.md#epoch-and-minibatch-interaction) · [Per-seed diagnostics](diagnostics.json) · [Update checks](update-checks.json) · [Tactics](tactics.md)
