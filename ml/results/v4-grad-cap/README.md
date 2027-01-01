# V4 gradient norm cap (linear = 0.5)

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | cap1 | 79.58 | 29.99% | 71.59% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | cap1 | 78.21 | 49.49% | 70.51% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | cap1 | 76.62 | 64.01% | 68.89% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## CAP1 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | linear | -0.658 [-3.63, +2.32] | -1.28 | -0.43 | -0.55 |
| v3a-20m | v4 | +3.703 [+0.49, +6.91] | +5.48 | +3.17 | +2.29 |
| v3a-20m | original | -0.146 [-3.53, +3.23] | +0.59 | +0.25 | -0.26 |
| v3a-20m | averaged | -1.392 [-4.66, +1.88] | -2.51 | -0.82 | -1.10 |
| v2 | linear | -0.549 [-3.17, +2.07] | -0.94 | -0.32 | -0.42 |
| v2 | v4 | +4.023 [+1.61, +6.43] | +8.70 | +3.44 | +2.46 |
| v2 | original | +0.566 [-1.90, +3.03] | +2.38 | +0.85 | +0.18 |
| v2 | averaged | -0.807 [-3.49, +1.88] | -0.25 | -0.33 | -0.74 |
| heuristic | linear | -0.752 [-2.72, +1.21] | -1.28 | -0.48 | -0.58 |
| heuristic | v4 | +2.224 [+0.53, +3.92] | +4.23 | +1.81 | +1.41 |
| heuristic | original | +1.530 [+0.08, +2.99] | +4.78 | +1.69 | +0.99 |
| heuristic | averaged | -0.449 [-2.21, +1.31] | +1.09 | +0.03 | -0.44 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | cap1 | 77.44 | 27.28% | 69.73% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | cap1 | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | cap1 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | cap1 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | cap1 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
