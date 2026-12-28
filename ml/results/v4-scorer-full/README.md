# 256×256 scorer versus d1 (256) and d2 (140×140) at 20M

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | d1 | 78.78 | 28.20% | 70.86% |
| v3a-20m | d2 | 78.18 | 27.64% | 70.41% |
| v3a-20m | d2w256 | 78.98 | 29.60% | 70.96% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | d1 | 77.11 | 47.47% | 69.55% |
| v2 | d2 | 76.49 | 45.61% | 69.08% |
| v2 | d2w256 | 77.42 | 46.60% | 69.74% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | d1 | 75.68 | 62.26% | 68.11% |
| heuristic | d2 | 76.06 | 63.33% | 68.48% |
| heuristic | d2w256 | 75.99 | 62.78% | 68.32% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | d1 | 74.49 | 22.13% | 67.16% |
| v3a-20m | d2 | 73.72 | 19.60% | 66.67% |
| v3a-20m | d2w256 | 75.66 | 23.62% | 68.18% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | d1 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | d2 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 55 | d2w256 | 7H / 2S | 3C / AH | 7H / 2S | 5S / AH | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | d1 | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | d2 | 7H / 2S | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | d2w256 | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH |
