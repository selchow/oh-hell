# V4 initial learning rates

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | lower | 79.45 | 30.16% | 71.42% |
| v3a-20m | higher | 80.07 | 30.74% | 71.96% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | lower | 78.00 | 49.13% | 70.28% |
| v2 | higher | 78.11 | 48.66% | 70.39% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | lower | 76.46 | 63.67% | 68.72% |
| heuristic | higher | 76.86 | 64.13% | 69.05% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## LOWER minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | higher | -0.623 [-1.27, +0.03] | -0.58 | -0.54 | -0.33 |
| v3a-20m | linear | -0.788 [-3.47, +1.90] | -1.12 | -0.60 | -0.55 |
| v3a-20m | v4 | +3.572 [+0.65, +6.49] | +5.65 | +3.00 | +2.29 |
| v3a-20m | original | -0.276 [-3.34, +2.79] | +0.76 | +0.07 | -0.26 |
| v3a-20m | averaged | -1.523 [-4.47, +1.42] | -2.35 | -0.99 | -1.10 |
| v2 | higher | -0.118 [-0.21, -0.03] | +0.47 | -0.12 | +0.16 |
| v2 | linear | -0.761 [-3.99, +2.47] | -1.29 | -0.55 | -0.54 |
| v2 | v4 | +3.811 [+0.79, +6.83] | +8.35 | +3.21 | +2.35 |
| v2 | original | +0.354 [-2.63, +3.34] | +2.02 | +0.62 | +0.07 |
| v2 | averaged | -1.019 [-4.32, +2.28] | -0.61 | -0.56 | -0.86 |
| heuristic | higher | -0.403 [-1.47, +0.66] | -0.46 | -0.33 | -0.17 |
| heuristic | linear | -0.908 [-3.22, +1.41] | -1.62 | -0.66 | -0.68 |
| heuristic | v4 | +2.067 [-0.08, +4.22] | +3.89 | +1.64 | +1.31 |
| heuristic | original | +1.373 [-0.13, +2.88] | +4.44 | +1.51 | +0.88 |
| heuristic | averaged | -0.606 [-2.58, +1.37] | +0.75 | -0.15 | -0.54 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | lower | 75.81 | 25.21% | 68.39% |
| v3a-20m | higher | 77.16 | 26.30% | 69.56% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | lower | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | higher | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | lower | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 56 | higher | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | lower | 5S / 2S | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 57 | higher | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | lower | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | higher | 7H / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / AH |
