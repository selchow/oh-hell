# Card scorer width with 96-wide strategy at 20M

[Seed 55](55.json) · [Seed 56](56.json)

## Final match outcomes

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.81 | 29.90% | 71.40% |
| v3a-20m | v4 | 76.13 | 25.13% | 68.61% |
| v3a-20m | card256 | 78.78 | 28.20% | 70.86% |
| v3a-20m | card128 | 76.98 | 26.75% | 69.36% |
| v3a-20m | card384 | 78.64 | 28.28% | 70.71% |
| v3a-20m | card512 | 78.27 | 29.17% | 70.43% |
| v3a-20m | averaged | 80.95 | 32.59% | 72.38% |
| v2 | original | 77.53 | 47.19% | 69.55% |
| v2 | v4 | 74.41 | 41.25% | 67.23% |
| v2 | card256 | 77.11 | 47.47% | 69.55% |
| v2 | card128 | 75.96 | 43.95% | 68.57% |
| v2 | card384 | 77.07 | 46.57% | 69.45% |
| v2 | card512 | 76.54 | 45.45% | 69.04% |
| v2 | averaged | 79.27 | 50.13% | 71.05% |
| heuristic | original | 74.68 | 58.71% | 66.85% |
| heuristic | v4 | 74.59 | 59.67% | 67.19% |
| heuristic | card256 | 75.68 | 62.26% | 68.11% |
| heuristic | card128 | 75.06 | 61.07% | 67.66% |
| heuristic | card384 | 75.52 | 61.70% | 67.92% |
| heuristic | card512 | 75.50 | 61.79% | 67.97% |
| heuristic | averaged | 76.98 | 62.86% | 68.78% |

## 10M against V3-A

Training seeds 55, 56, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.57 | 24.42% | 68.64% |
| v3a-20m | v4 | 71.63 | 17.69% | 64.89% |
| v3a-20m | card256 | 74.49 | 22.13% | 67.16% |
| v3a-20m | card128 | 73.62 | 21.01% | 66.59% |
| v3a-20m | card384 | 74.89 | 22.43% | 67.57% |
| v3a-20m | card512 | 73.98 | 21.35% | 66.99% |
| v3a-20m | averaged | 78.28 | 28.59% | 70.10% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | card256 | 5S / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | card128 | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | card384 | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | card512 | 7H / 2S | 5S / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | card256 | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | card128 | 3C / AH | 7H / 2S | 3C / 2S | 5S / AH | 7H / AH |
| 56 | card384 | 7H / AH | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | card512 | 3C / 2S | 3C / 2S | 7H / AH | 7H / 2S | 7H / 2S |

## Differences from V4.8 (card256) against V3-A

| Seed | Width | Training min | Δ points | Δ win share (pp) | Δ exact (pp) |
|---|---|---|---|---|---|
| 55 | 128 | 48.8 | -2.26 | -1.38 | -1.77 |
| 55 | 384 | 64.9 | +0.47 | +1.61 | +0.43 |
| 55 | 512 | 73.4 | +0.04 | +1.46 | +0.08 |
| 56 | 128 | 49.2 | -1.34 | -1.52 | -1.22 |
| 56 | 384 | 65.3 | -0.75 | -1.45 | -0.74 |
| 56 | 512 | 72.8 | -1.05 | +0.48 | -0.94 |
