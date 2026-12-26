# V4.2 suit encoder width at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.58 | 28.40% | 71.25% |
| v3a-20m | v4 | 75.87 | 23.26% | 68.42% |
| v3a-20m | card256 | 76.75 | 25.12% | 69.16% |
| v3a-20m | suit128 | 75.19 | 22.21% | 67.81% |
| v3a-20m | averaged | 81.10 | 31.78% | 72.53% |
| v2 | original | 77.62 | 46.50% | 69.69% |
| v2 | v4 | 74.72 | 41.22% | 67.57% |
| v2 | card256 | 75.70 | 43.62% | 68.37% |
| v2 | suit128 | 74.29 | 41.52% | 67.16% |
| v2 | averaged | 79.30 | 50.79% | 71.10% |
| heuristic | original | 75.19 | 59.64% | 67.35% |
| heuristic | v4 | 73.56 | 57.76% | 66.40% |
| heuristic | card256 | 73.89 | 59.04% | 66.64% |
| heuristic | suit128 | 72.66 | 57.29% | 65.63% |
| heuristic | averaged | 76.99 | 62.99% | 68.85% |

## SUIT128 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | card256 | -1.564 [-2.40, -0.73] | -2.91 | -1.36 | -0.96 |
| v3a-20m | v4 | -0.676 [-1.50, +0.15] | -1.05 | -0.62 | -0.43 |
| v3a-20m | original | -4.388 [-5.23, -3.55] | -6.20 | -3.44 | -2.85 |
| v3a-20m | averaged | -5.914 [-6.80, -5.03] | -9.57 | -4.73 | -3.90 |
| v2 | card256 | -1.409 [-1.72, -1.09] | -2.10 | -1.20 | -0.70 |
| v2 | v4 | -0.430 [-0.88, +0.02] | +0.30 | -0.40 | -0.29 |
| v2 | original | -3.326 [-4.27, -2.38] | -4.98 | -2.53 | -2.09 |
| v2 | averaged | -5.003 [-5.61, -4.40] | -9.27 | -3.93 | -3.35 |
| heuristic | card256 | -1.224 [-1.70, -0.75] | -1.75 | -1.01 | -0.66 |
| heuristic | v4 | -0.899 [-1.58, -0.22] | -0.47 | -0.76 | -0.65 |
| heuristic | original | -2.533 [-3.59, -1.48] | -2.35 | -1.71 | -1.50 |
| heuristic | averaged | -4.324 [-5.25, -3.40] | -5.71 | -3.22 | -2.83 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 75.35 | 22.93% | 67.65% |
| v3a-20m | v4 | 71.64 | 18.32% | 64.87% |
| v3a-20m | card256 | 72.42 | 18.40% | 65.53% |
| v3a-20m | suit128 | 71.29 | 17.81% | 64.57% |
| v3a-20m | averaged | 77.68 | 26.73% | 69.62% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | card256 | 3C / AH | 3C / AH | 7H / AH | 7H / AH | 7H / AH |
| 55 | suit128 | 7H / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | card256 | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | suit128 | 5S / 2S | 7H / 2S | 5S / AH | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | card256 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | suit128 | 7H / AH | 3C / AH | 3C / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | card256 | 3C / 2S | 5S / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 58 | suit128 | 3C / 2S | 7H / 2S | 5S / 2S | 7H / AH | 7H / 2S |
