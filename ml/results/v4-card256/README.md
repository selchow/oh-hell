# V4 card scorer width at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.77 | 30.42% | 71.38% |
| v3a-20m | v4 | 76.01 | 24.18% | 68.55% |
| v3a-20m | card256 | 77.09 | 25.91% | 69.39% |
| v3a-20m | averaged | 81.61 | 34.22% | 72.92% |
| v2 | original | 77.76 | 45.95% | 69.77% |
| v2 | v4 | 75.07 | 41.26% | 67.84% |
| v2 | card256 | 75.44 | 42.14% | 68.11% |
| v2 | averaged | 79.52 | 49.99% | 71.26% |
| heuristic | original | 75.10 | 59.48% | 67.28% |
| heuristic | v4 | 73.57 | 57.51% | 66.40% |
| heuristic | card256 | 73.99 | 57.93% | 66.71% |
| heuristic | averaged | 76.90 | 63.24% | 68.79% |

## CARD256 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | v4 | +1.081 [+0.36, +1.80] | +1.73 | +0.84 | +0.80 |
| v3a-20m | original | -2.678 [-2.88, -2.47] | -4.51 | -1.99 | -1.62 |
| v3a-20m | averaged | -4.523 [-4.92, -4.12] | -8.31 | -3.53 | -3.00 |
| v2 | v4 | +0.369 [-0.38, +1.12] | +0.88 | +0.26 | +0.19 |
| v2 | original | -2.322 [-2.69, -1.95] | -3.80 | -1.66 | -1.62 |
| v2 | averaged | -4.083 [-4.43, -3.74] | -7.85 | -3.15 | -2.93 |
| heuristic | v4 | +0.420 [+0.03, +0.81] | +0.43 | +0.31 | +0.07 |
| heuristic | original | -1.118 [-1.80, -0.44] | -1.55 | -0.56 | -0.75 |
| heuristic | averaged | -2.910 [-3.68, -2.14] | -5.31 | -2.08 | -1.96 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 75.72 | 23.46% | 68.04% |
| v3a-20m | v4 | 71.68 | 18.08% | 64.95% |
| v3a-20m | card256 | 72.65 | 19.25% | 65.82% |
| v3a-20m | averaged | 77.92 | 26.22% | 69.89% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | card256 | 3C / AH | 3C / AH | 7H / AH | 7H / AH | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | card256 | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | card256 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | card256 | 3C / 2S | 5S / 2S | 7H / 2S | 7H / AH | 7H / AH |
