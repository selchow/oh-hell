# V4 PPO epochs (linear = 6 epochs)

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | epochs2 | 71.02 | 16.72% | 65.05% |
| v3a-20m | epochs4 | 77.36 | 26.17% | 70.00% |
| v3a-20m | epochs8 | 79.54 | 29.77% | 71.59% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | epochs2 | 69.36 | 31.36% | 63.71% |
| v2 | epochs4 | 75.92 | 44.34% | 68.87% |
| v2 | epochs8 | 77.98 | 48.74% | 70.36% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | epochs2 | 68.23 | 46.29% | 62.64% |
| heuristic | epochs4 | 75.27 | 61.34% | 68.13% |
| heuristic | epochs8 | 76.57 | 63.79% | 68.89% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## EPOCHS2 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | epochs8 | -8.518 [-11.57, -5.47] | -13.06 | -6.55 | -6.22 |
| v3a-20m | epochs4 | -6.337 [-10.37, -2.30] | -9.46 | -4.95 | -4.59 |
| v3a-20m | linear | -9.216 [-11.61, -6.82] | -14.56 | -6.97 | -6.77 |
| v3a-20m | v4 | -4.856 [-7.18, -2.54] | -7.79 | -3.37 | -3.93 |
| v3a-20m | original | -8.704 [-11.10, -6.31] | -12.68 | -6.30 | -6.48 |
| v3a-20m | averaged | -9.951 [-12.20, -7.70] | -15.79 | -7.36 | -7.32 |
| v2 | epochs8 | -8.620 [-11.34, -5.90] | -17.38 | -6.65 | -6.09 |
| v2 | epochs4 | -6.558 [-10.41, -2.70] | -12.99 | -5.16 | -4.64 |
| v2 | linear | -9.396 [-11.67, -7.12] | -19.07 | -7.12 | -6.79 |
| v2 | v4 | -4.824 [-6.92, -2.73] | -9.43 | -3.36 | -3.90 |
| v2 | original | -8.281 [-10.06, -6.50] | -15.75 | -5.95 | -6.18 |
| v2 | averaged | -9.654 [-12.05, -7.25] | -18.38 | -7.13 | -7.10 |
| heuristic | epochs8 | -8.337 [-12.21, -4.47] | -17.50 | -6.24 | -6.41 |
| heuristic | epochs4 | -7.033 [-12.95, -1.12] | -15.05 | -5.48 | -5.43 |
| heuristic | linear | -9.136 [-13.00, -5.27] | -19.00 | -6.73 | -7.03 |
| heuristic | v4 | -6.160 [-10.58, -1.74] | -13.49 | -4.43 | -5.03 |
| heuristic | original | -6.854 [-10.36, -3.35] | -12.93 | -4.56 | -5.46 |
| heuristic | averaged | -8.833 [-12.91, -4.76] | -16.63 | -6.22 | -6.89 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | epochs2 | 68.30 | 14.18% | 62.66% |
| v3a-20m | epochs4 | 75.04 | 23.12% | 68.16% |
| v3a-20m | epochs8 | 76.77 | 25.62% | 69.23% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | epochs2 | 5S / AH | 5S / AH | 7H / AH | 7H / AH | 7H / AH |
| 55 | epochs4 | 5S / AH | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | epochs8 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | epochs2 | 3C / AH | 3C / AH | 7H / AH | 7H / 2S | 7H / AH |
| 56 | epochs4 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | epochs8 | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | epochs2 | 7H / AH | 7H / AH | 7H / 2S | 7H / AH | 7H / AH |
| 57 | epochs4 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | epochs8 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | epochs2 | 3C / 2S | 7H / 2S | 7H / AH | 7H / AH | 7H / AH |
| 58 | epochs4 | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
| 58 | epochs8 | 3C / 2S | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S |
