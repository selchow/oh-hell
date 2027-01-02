# V4 bid entropy decay over 20M steps

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | linear | 80.44 | 31.88% | 72.09% |
| v3a-20m | bid02 | 80.17 | 30.41% | 72.00% |
| v3a-20m | bid04 | 80.45 | 32.05% | 72.17% |
| v3a-20m | bid08 | 81.33 | 33.67% | 72.70% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | linear | 79.12 | 52.09% | 71.04% |
| v2 | bid02 | 78.41 | 50.49% | 70.59% |
| v2 | bid04 | 78.75 | 50.36% | 70.81% |
| v2 | bid08 | 79.87 | 52.11% | 71.52% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | linear | 77.58 | 65.60% | 69.43% |
| heuristic | bid02 | 77.85 | 65.58% | 69.84% |
| heuristic | bid04 | 77.43 | 64.89% | 69.40% |
| heuristic | bid08 | 77.51 | 65.16% | 69.21% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | linear | 77.77 | 28.65% | 69.88% |
| v3a-20m | bid02 | 77.27 | 28.12% | 69.47% |
| v3a-20m | bid04 | 77.71 | 28.45% | 69.86% |
| v3a-20m | bid08 | 78.74 | 30.21% | 70.55% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | bid02 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 55 | bid04 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | bid08 | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH | 7H / AH |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | bid02 | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | bid04 | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | bid08 | 3C / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
