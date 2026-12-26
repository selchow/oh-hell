# Strategy width confirmation

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | compact | 77.40 | 26.44% | 69.68% |
| v3a-20m | w128 | 78.26 | 27.39% | 70.41% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | compact | 75.93 | 44.14% | 68.52% |
| v2 | w128 | 76.81 | 45.74% | 69.27% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | compact | 75.05 | 60.81% | 67.59% |
| heuristic | w128 | 75.60 | 61.96% | 68.02% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

128 minus 256 points against V3-A with approximate 95% interval across four seeds on fixed deals +0.860 [+0.35, +1.37]

# Narrower widths on seeds 55 and 56

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | compact | 77.53 | 26.17% | 69.75% |
| v3a-20m | w128 | 78.22 | 27.55% | 70.37% |
| v3a-20m | w96 | 78.78 | 28.20% | 70.86% |
| v3a-20m | w64 | 77.90 | 27.55% | 70.11% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | compact | 76.14 | 45.45% | 68.64% |
| v2 | w128 | 76.97 | 47.08% | 69.38% |
| v2 | w96 | 77.11 | 47.47% | 69.55% |
| v2 | w64 | 76.49 | 45.57% | 68.99% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | compact | 75.14 | 61.36% | 67.63% |
| heuristic | w128 | 75.64 | 61.30% | 68.06% |
| heuristic | w96 | 75.68 | 62.26% | 68.11% |
| heuristic | w64 | 75.84 | 61.57% | 68.25% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | compact | 73.02 | 19.24% | 66.02% |
| v3a-20m | w128 | 73.47 | 20.08% | 66.34% |
| v3a-20m | w96 | 74.49 | 22.13% | 67.16% |
| v3a-20m | w64 | 74.15 | 22.79% | 67.05% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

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
