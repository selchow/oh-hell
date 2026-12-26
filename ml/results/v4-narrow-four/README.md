# Strategy widths at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | compact | 77.40 | 26.44% | 69.68% |
| v3a-20m | w128 | 78.26 | 27.39% | 70.41% |
| v3a-20m | w96 | 78.55 | 27.86% | 70.66% |
| v3a-20m | w64 | 77.94 | 26.84% | 70.15% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | compact | 75.93 | 44.14% | 68.52% |
| v2 | w128 | 76.81 | 45.74% | 69.27% |
| v2 | w96 | 77.06 | 47.33% | 69.48% |
| v2 | w64 | 76.43 | 45.60% | 68.95% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | compact | 75.05 | 60.81% | 67.59% |
| heuristic | w128 | 75.60 | 61.96% | 68.02% |
| heuristic | w96 | 75.58 | 62.28% | 68.04% |
| heuristic | w64 | 75.70 | 62.14% | 68.16% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## W96 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | w64 | +0.610 [-1.77, +3.00] | +1.02 | +0.51 | +0.33 |
| v3a-20m | w128 | +0.292 [-0.73, +1.31] | +0.47 | +0.25 | +0.12 |
| v3a-20m | compact | +1.152 [-0.12, +2.43] | +1.42 | +0.98 | +0.77 |
| v3a-20m | v4 | +2.672 [+2.16, +3.18] | +3.35 | +2.24 | +1.74 |
| v3a-20m | original | -1.176 [-1.97, -0.38] | -1.54 | -0.68 | -0.81 |
| v3a-20m | averaged | -2.423 [-3.27, -1.57] | -4.65 | -1.75 | -1.65 |
| v2 | w64 | +0.623 [-1.71, +2.96] | +1.73 | +0.53 | +0.38 |
| v2 | w128 | +0.248 [-0.70, +1.20] | +1.59 | +0.21 | +0.15 |
| v2 | compact | +1.127 [+0.00, +2.25] | +3.19 | +0.97 | +0.70 |
| v2 | v4 | +2.872 [+2.20, +3.55] | +6.54 | +2.41 | +1.82 |
| v2 | original | -0.586 [-1.58, +0.40] | +0.22 | -0.17 | -0.47 |
| v2 | averaged | -1.958 [-3.06, -0.85] | -2.41 | -1.36 | -1.39 |
| heuristic | w64 | -0.120 [-1.27, +1.03] | +0.14 | -0.12 | -0.07 |
| heuristic | w128 | -0.012 [-0.79, +0.77] | +0.32 | +0.02 | +0.03 |
| heuristic | compact | +0.534 [-0.41, +1.48] | +1.47 | +0.44 | +0.35 |
| heuristic | v4 | +1.189 [+0.91, +1.47] | +2.50 | +0.96 | +0.83 |
| heuristic | original | +0.496 [-0.62, +1.61] | +3.05 | +0.83 | +0.41 |
| heuristic | averaged | -1.484 [-2.14, -0.82] | -0.64 | -0.82 | -1.02 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | compact | 72.95 | 19.08% | 65.98% |
| v3a-20m | w128 | 73.74 | 20.47% | 66.66% |
| v3a-20m | w96 | 74.31 | 21.85% | 67.05% |
| v3a-20m | w64 | 74.23 | 22.52% | 67.07% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | compact | 7H / AH | 7H / 2S | 7H / 2S | 3C / 2S | 7H / 2S |
| 55 | w128 | 3C / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 55 | w96 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | w64 | 7H / AH | 7H / 2S | 7H / AH | 7H / 2S | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | compact | 5S / 2S | 3C / AH | 7H / AH | 7H / AH | 7H / AH |
| 56 | w128 | 5S / 2S | 7H / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | w96 | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | w64 | 3C / 2S | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | compact | 3C / 2S | 3C / 2S | 7H / 2S | 5S / 2S | 7H / 2S |
| 57 | w128 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 57 | w96 | 5S / 2S | 3C / AH | 7H / 2S | 7H / 2S | 7H / AH |
| 57 | w64 | 3C / AH | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | compact | 5S / AH | 7H / 2S | 7H / 2S | 3C / 2S | 7H / 2S |
| 58 | w128 | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 58 | w96 | 7H / 2S | 3C / AH | 5S / 2S | 7H / AH | 7H / 2S |
| 58 | w64 | 3C / AH | 5S / AH | 7H / 2S | 7H / AH | 7H / 2S |

## Matched points against V3-A

| Seed | 96 minus 128 | 64 minus 128 | 64 minus 96 |
|---|---:|---:|---:|
| 55 | -0.079 | -2.013 | -1.934 |
| 56 | +1.208 | +1.380 | +0.173 |
| 57 | -0.219 | +0.895 | +1.114 |
| 58 | +0.258 | -1.536 | -1.794 |
| Mean [95% interval] | +0.292 [-0.73, +1.31] | -0.318 [-3.03, +2.39] | -0.610 [-3.00, +1.77] |
