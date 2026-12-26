# V4.5 sum plus maximum at 20M

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | card256 | 77.04 | 25.79% | 69.32% |
| v3a-20m | compact | 77.53 | 26.17% | 69.75% |
| v3a-20m | summax | 76.92 | 25.71% | 69.36% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | card256 | 75.30 | 43.12% | 67.94% |
| v2 | compact | 76.14 | 45.45% | 68.64% |
| v2 | summax | 75.75 | 43.75% | 68.44% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | card256 | 74.59 | 59.38% | 67.16% |
| heuristic | compact | 75.14 | 61.36% | 67.63% |
| heuristic | summax | 74.71 | 59.67% | 67.38% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | card256 | 72.23 | 18.62% | 65.33% |
| v3a-20m | compact | 73.02 | 19.24% | 66.02% |
| v3a-20m | summax | 72.96 | 19.01% | 66.03% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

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
