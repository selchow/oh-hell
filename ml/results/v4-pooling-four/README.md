# V4.4 and V4.5 at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | card256 | 76.64 | 25.29% | 69.02% |
| v3a-20m | compact | 77.40 | 26.44% | 69.68% |
| v3a-20m | summax | 76.62 | 25.07% | 69.08% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | card256 | 75.10 | 42.33% | 67.80% |
| v2 | compact | 75.93 | 44.14% | 68.52% |
| v2 | summax | 75.36 | 43.16% | 68.08% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | card256 | 74.41 | 59.76% | 67.03% |
| heuristic | compact | 75.05 | 60.81% | 67.59% |
| heuristic | summax | 74.43 | 59.11% | 67.13% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## SUMMAX minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | compact | -0.778 [-2.88, +1.33] | -1.38 | -0.60 | -0.48 |
| v3a-20m | card256 | -0.025 [-1.21, +1.16] | -0.23 | +0.06 | -0.03 |
| v3a-20m | v4 | +0.742 [-0.42, +1.90] | +0.56 | +0.66 | +0.48 |
| v3a-20m | original | -3.107 [-3.98, -2.23] | -4.33 | -2.26 | -2.07 |
| v3a-20m | averaged | -4.353 [-5.35, -3.35] | -7.44 | -3.33 | -2.91 |
| v2 | compact | -0.574 [-2.57, +1.42] | -0.97 | -0.44 | -0.44 |
| v2 | card256 | +0.253 [-0.93, +1.44] | +0.84 | +0.28 | +0.22 |
| v2 | v4 | +1.170 [+0.28, +2.06] | +2.38 | +1.00 | +0.68 |
| v2 | original | -2.287 [-3.34, -1.24] | -3.94 | -1.58 | -1.60 |
| v2 | averaged | -3.659 [-4.49, -2.83] | -6.58 | -2.77 | -2.52 |
| heuristic | compact | -0.620 [-1.79, +0.55] | -1.70 | -0.47 | -0.45 |
| heuristic | card256 | +0.021 [-0.32, +0.36] | -0.64 | +0.09 | -0.05 |
| heuristic | v4 | +0.036 [-0.36, +0.43] | -0.67 | +0.05 | +0.03 |
| heuristic | original | -0.658 [-2.00, +0.69] | -0.11 | -0.08 | -0.40 |
| heuristic | averaged | -2.637 [-3.43, -1.84] | -3.80 | -1.74 | -1.82 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | card256 | 72.44 | 18.91% | 65.56% |
| v3a-20m | compact | 72.95 | 19.08% | 65.98% |
| v3a-20m | summax | 72.88 | 19.61% | 65.96% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | card256 | 3C / AH | 3C / AH | 7H / AH | 7H / AH | 7H / AH |
| 55 | compact | 7H / AH | 7H / 2S | 7H / 2S | 3C / 2S | 7H / 2S |
| 55 | summax | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | card256 | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | compact | 5S / 2S | 3C / AH | 7H / AH | 7H / AH | 7H / AH |
| 56 | summax | 7H / AH | 5S / 2S | 7H / 2S | 5S / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | card256 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | compact | 3C / 2S | 3C / 2S | 7H / 2S | 5S / 2S | 7H / 2S |
| 57 | summax | 7H / AH | 7H / AH | 3C / AH | 3C / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | card256 | 3C / 2S | 5S / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 58 | compact | 5S / AH | 7H / 2S | 7H / 2S | 3C / 2S | 7H / 2S |
| 58 | summax | 7H / AH | 3C / 2S | 3C / 2S | 7H / AH | 7H / AH |

## Matched point differences against V3-A

| Seed | Compact minus V4.1 | Sum plus max minus compact |
|---|---:|---:|
| 55 | +1.25 | -2.21 |
| 56 | -0.26 | +0.99 |
| 57 | +0.73 | -1.00 |
| 58 | +1.29 | -0.90 |
| Mean [95% interval] | +0.753 [-0.40, +1.90] | -0.778 [-2.88, +1.33] |
