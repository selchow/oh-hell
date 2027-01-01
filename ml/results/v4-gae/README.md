# V4 PPO GAE lambda (linear = 0.95)

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | gae90 | 80.29 | 31.00% | 72.10% |
| v3a-20m | gae100 | 80.07 | 30.88% | 71.87% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | gae90 | 78.48 | 50.40% | 70.64% |
| v2 | gae100 | 78.04 | 48.89% | 70.26% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | gae90 | 76.38 | 63.38% | 68.58% |
| heuristic | gae100 | 77.06 | 64.95% | 69.19% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## GAE90 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | gae100 | +0.222 [-3.19, +3.64] | +0.12 | +0.23 | -0.01 |
| v3a-20m | linear | +0.054 [-2.87, +2.98] | -0.27 | +0.08 | -0.03 |
| v3a-20m | v4 | +4.414 [+1.26, +7.57] | +6.49 | +3.68 | +2.81 |
| v3a-20m | original | +0.566 [-2.74, +3.88] | +1.60 | +0.75 | +0.26 |
| v3a-20m | averaged | -0.681 [-3.88, +2.52] | -1.50 | -0.31 | -0.58 |
| v2 | gae100 | +0.439 [-3.16, +4.03] | +1.51 | +0.38 | +0.18 |
| v2 | linear | -0.274 [-3.31, +2.76] | -0.02 | -0.19 | -0.34 |
| v2 | v4 | +4.297 [+1.44, +7.15] | +9.61 | +3.57 | +2.55 |
| v2 | original | +0.840 [-2.16, +3.84] | +3.29 | +0.98 | +0.27 |
| v2 | averaged | -0.532 [-3.72, +2.66] | +0.66 | -0.20 | -0.65 |
| heuristic | gae100 | -0.683 [-1.86, +0.49] | -1.57 | -0.61 | -0.60 |
| heuristic | linear | -0.988 [-3.01, +1.04] | -1.91 | -0.80 | -0.74 |
| heuristic | v4 | +1.988 [+0.37, +3.60] | +3.60 | +1.50 | +1.25 |
| heuristic | original | +1.294 [-0.30, +2.89] | +4.16 | +1.37 | +0.82 |
| heuristic | averaged | -0.686 [-2.47, +1.10] | +0.47 | -0.29 | -0.61 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | gae90 | 78.00 | 27.93% | 70.19% |
| v3a-20m | gae100 | 76.21 | 25.77% | 68.72% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | gae90 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | gae100 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | gae90 | 7H / AH | 5S / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | gae100 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | gae90 | 5S / AH | 7H / AH | 7H / 2S | 7H / AH | 7H / AH |
| 57 | gae100 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | gae90 | 3C / AH | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | gae100 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
