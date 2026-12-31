# V4 PPO minibatches (linear = 512)

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | batch256 | 80.70 | 32.17% | 72.34% |
| v3a-20m | batch1024 | 78.14 | 27.52% | 70.50% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | batch256 | 79.13 | 50.90% | 71.10% |
| v2 | batch1024 | 76.58 | 44.78% | 69.27% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | batch256 | 77.07 | 64.96% | 69.05% |
| heuristic | batch1024 | 75.90 | 62.63% | 68.47% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## BATCH256 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | batch1024 | +2.553 [-0.39, +5.49] | +4.65 | +1.84 | +1.92 |
| v3a-20m | linear | +0.459 [-0.63, +1.55] | +0.89 | +0.32 | +0.36 |
| v3a-20m | v4 | +4.819 [+3.56, +6.08] | +7.66 | +3.91 | +3.20 |
| v3a-20m | original | +0.971 [+0.07, +1.87] | +2.77 | +0.99 | +0.65 |
| v3a-20m | averaged | -0.276 [-1.04, +0.49] | -0.34 | -0.08 | -0.19 |
| v2 | batch1024 | +2.543 [+0.35, +4.73] | +6.11 | +1.83 | +1.76 |
| v2 | linear | +0.369 [-0.94, +1.68] | +0.48 | +0.27 | +0.21 |
| v2 | v4 | +4.941 [+3.88, +6.00] | +10.11 | +4.03 | +3.09 |
| v2 | original | +1.483 [+0.74, +2.22] | +3.79 | +1.44 | +0.81 |
| v2 | averaged | +0.111 [-1.11, +1.33] | +1.16 | +0.26 | -0.11 |
| heuristic | batch1024 | +1.165 [-0.77, +3.10] | +2.33 | +0.57 | +0.91 |
| heuristic | linear | -0.300 [-1.09, +0.49] | -0.32 | -0.33 | -0.18 |
| heuristic | v4 | +2.675 [+2.14, +3.21] | +5.18 | +1.97 | +1.82 |
| heuristic | original | +1.982 [+1.11, +2.85] | +5.74 | +1.84 | +1.39 |
| heuristic | averaged | +0.002 [-0.64, +0.64] | +2.05 | +0.18 | -0.04 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | batch256 | 77.77 | 27.80% | 69.94% |
| v3a-20m | batch1024 | 75.23 | 23.87% | 68.07% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | batch256 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | batch1024 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | batch256 | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | batch1024 | 5S / 2S | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | batch256 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | batch1024 | 5S / AH | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | batch256 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | batch1024 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
