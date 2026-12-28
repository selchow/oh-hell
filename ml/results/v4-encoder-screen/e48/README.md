# e48 versus e64 at 20M

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | e64 | 79.00 | 29.03% | 70.91% |
| v3a-20m | e48 | 79.49 | 29.93% | 71.38% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | e64 | 77.72 | 48.55% | 69.94% |
| v2 | e48 | 78.03 | 48.91% | 70.22% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | e64 | 76.25 | 63.02% | 68.50% |
| heuristic | e48 | 77.04 | 65.42% | 69.16% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | e64 | 74.72 | 23.03% | 67.62% |
| v3a-20m | e48 | 75.25 | 24.06% | 67.85% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | e64 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 55 | e48 | 5S / AH | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | e64 | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH | 7H / AH |
| 56 | e48 | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
