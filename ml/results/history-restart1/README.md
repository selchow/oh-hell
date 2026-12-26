# Completed cards by opponent at 20M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | baseline | 79.43 | 29.70% | 71.14% |
| v3a-20m | history | 77.72 | 26.07% | 69.81% |
| v2 | baseline | 77.01 | 45.87% | 69.13% |
| v2 | history | 74.97 | 40.69% | 67.54% |
| heuristic | baseline | 75.16 | 59.83% | 67.29% |
| heuristic | history | 73.50 | 57.28% | 66.03% |

## History minus baseline

Approximate 95% intervals over four training seeds on shared deals.

| Opponents | Δ points [95%] | Δ win share (pp) | Δ bid accuracy (pp) | Δ points 7–10 |
|---|---:|---:|---:|---:|
| v3a-20m | -1.710 [-1.91, -1.51] | -3.62 | -1.33 | -1.24 |
| v2 | -2.042 [-2.73, -1.35] | -5.18 | -1.59 | -1.60 |
| heuristic | -1.665 [-3.87, +0.54] | -2.55 | -1.26 | -1.30 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | baseline | 75.74 | 22.15% | 68.09% |
| v3a-20m | history | 73.22 | 18.32% | 66.09% |
| v3a-20m | hidden | 73.86 | 19.04% | 66.62% |

## 20M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | baseline | 79.43 | 29.70% | 71.14% |
| v3a-20m | history | 77.72 | 26.07% | 69.81% |
| v3a-20m | hidden | 78.19 | 26.47% | 70.18% |

Hidden zeros the trained history inputs at inference. This tests sensitivity to missing information under an unusual input distribution.
