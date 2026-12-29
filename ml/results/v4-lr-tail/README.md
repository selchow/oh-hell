# V4 learning rate after 10M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | moderate | 80.09 | 30.72% | 71.88% |
| v3a-20m | hold | 80.10 | 30.48% | 71.83% |
| v3a-20m | accelerated | 80.39 | 31.40% | 72.14% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | moderate | 78.58 | 50.47% | 70.68% |
| v2 | hold | 78.63 | 49.60% | 70.66% |
| v2 | accelerated | 78.67 | 50.25% | 70.77% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | moderate | 76.40 | 63.01% | 68.53% |
| heuristic | hold | 76.48 | 62.65% | 68.55% |
| heuristic | accelerated | 77.59 | 65.68% | 69.58% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## MODERATE minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | accelerated | -0.303 [-0.77, +0.17] | -0.68 | -0.26 | -0.10 |
| v3a-20m | hold | -0.012 [-0.37, +0.35] | +0.23 | +0.05 | +0.11 |
| v3a-20m | linear | -0.151 [-0.70, +0.40] | -0.56 | -0.14 | -0.05 |
| v3a-20m | v4 | +4.209 [+3.48, +4.94] | +6.21 | +3.46 | +2.79 |
| v3a-20m | original | +0.361 [-0.26, +0.98] | +1.32 | +0.53 | +0.24 |
| v3a-20m | averaged | -0.886 [-1.41, -0.36] | -1.79 | -0.53 | -0.60 |
| v2 | accelerated | -0.086 [-0.59, +0.41] | +0.21 | -0.09 | -0.00 |
| v2 | hold | -0.046 [-0.50, +0.40] | +0.87 | +0.02 | +0.10 |
| v2 | linear | -0.175 [-1.07, +0.72] | +0.04 | -0.15 | -0.09 |
| v2 | v4 | +4.397 [+3.73, +5.07] | +9.68 | +3.61 | +2.80 |
| v2 | original | +0.940 [+0.47, +1.41] | +3.36 | +1.02 | +0.52 |
| v2 | averaged | -0.433 [-1.14, +0.27] | +0.73 | -0.16 | -0.40 |
| heuristic | accelerated | -1.191 [-2.68, +0.30] | -2.68 | -1.05 | -0.90 |
| heuristic | hold | -0.080 [-1.43, +1.27] | +0.36 | -0.02 | +0.07 |
| heuristic | linear | -0.971 [-2.90, +0.96] | -2.28 | -0.85 | -0.63 |
| heuristic | v4 | +2.005 [+0.09, +3.92] | +3.23 | +1.45 | +1.36 |
| heuristic | original | +1.311 [+0.50, +2.12] | +3.78 | +1.32 | +0.93 |
| heuristic | averaged | -0.669 [-2.07, +0.73] | +0.09 | -0.34 | -0.49 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | moderate | 77.59 | 28.38% | 69.77% |
| v3a-20m | hold | 77.59 | 28.38% | 69.77% |
| v3a-20m | accelerated | 77.59 | 28.38% | 69.77% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | moderate | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | hold | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | accelerated | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | moderate | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | hold | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | accelerated | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | moderate | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | hold | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | accelerated | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | moderate | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | hold | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | accelerated | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
