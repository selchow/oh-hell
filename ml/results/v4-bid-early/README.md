# V4 bid entropy decay over 10M steps

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | linear | 80.44 | 31.88% | 72.09% |
| v3a-20m | bid04 | 80.96 | 32.13% | 72.49% |
| v3a-20m | bid08 | 80.80 | 32.01% | 72.39% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | linear | 79.12 | 52.09% | 71.04% |
| v2 | bid04 | 79.31 | 51.67% | 71.20% |
| v2 | bid08 | 79.28 | 51.31% | 71.17% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | linear | 77.58 | 65.60% | 69.43% |
| heuristic | bid04 | 77.05 | 64.40% | 68.98% |
| heuristic | bid08 | 78.03 | 65.69% | 69.83% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | linear | 77.77 | 28.65% | 69.88% |
| v3a-20m | bid04 | 77.72 | 29.59% | 69.87% |
| v3a-20m | bid08 | 78.10 | 28.33% | 70.12% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | bid04 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | bid08 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | bid04 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH |
| 56 | bid08 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
