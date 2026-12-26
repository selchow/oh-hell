# V4 shared suits at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.69 | 29.31% | 71.28% |
| v3a-20m | v4 | 75.99 | 24.23% | 68.48% |
| v3a-20m | averaged | 81.20 | 32.13% | 72.56% |
| v2 | original | 77.42 | 45.29% | 69.45% |
| v2 | v4 | 74.38 | 40.26% | 67.20% |
| v2 | averaged | 79.18 | 50.02% | 70.95% |
| heuristic | original | 75.30 | 60.32% | 67.37% |
| heuristic | v4 | 73.96 | 58.38% | 66.67% |
| heuristic | averaged | 76.96 | 62.85% | 68.78% |

## V4 minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | original | -3.697 [-5.28, -2.11] | -5.08 | -2.80 | -2.55 |
| v3a-20m | averaged | -5.211 [-6.46, -3.96] | -7.90 | -4.08 | -3.56 |
| v2 | original | -3.037 [-4.17, -1.90] | -5.03 | -2.24 | -1.96 |
| v2 | averaged | -4.793 [-6.03, -3.55] | -9.76 | -3.74 | -3.09 |
| heuristic | original | -1.337 [-2.23, -0.45] | -1.95 | -0.70 | -0.86 |
| heuristic | averaged | -3.004 [-3.65, -2.36] | -4.47 | -2.11 | -2.01 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 75.35 | 20.93% | 67.70% |
| v3a-20m | v4 | 71.30 | 17.28% | 64.63% |
| v3a-20m | averaged | 77.60 | 25.33% | 69.58% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
