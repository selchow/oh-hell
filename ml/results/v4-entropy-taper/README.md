# V4 entropy taper vs fixed 0.005 after 10M

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

## Final match outcomes

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 79.73 | 29.40% | 71.35% |
| v3a-20m | v4 | 75.88 | 24.51% | 68.42% |
| v3a-20m | linear | 80.24 | 31.27% | 72.02% |
| v3a-20m | taper | 80.70 | 31.54% | 72.32% |
| v3a-20m | averaged | 80.97 | 32.51% | 72.41% |
| v2 | original | 77.64 | 47.11% | 69.66% |
| v2 | v4 | 74.19 | 40.79% | 67.07% |
| v2 | linear | 78.76 | 50.42% | 70.83% |
| v2 | taper | 78.98 | 50.77% | 70.96% |
| v2 | averaged | 79.02 | 49.74% | 70.84% |
| heuristic | original | 75.09 | 59.22% | 67.21% |
| heuristic | v4 | 74.39 | 59.78% | 67.08% |
| heuristic | linear | 77.37 | 65.29% | 69.37% |
| heuristic | taper | 77.50 | 65.44% | 69.41% |
| heuristic | averaged | 77.07 | 62.91% | 68.86% |

## TAPER minus each reference

Approximate 95% intervals over four training seeds on fixed deals.

| Opponent | Reference | Δ points [95%] | Δ win share (pp) | Δ exact (pp) | Δ points 7–10 |
|---|---|---:|---:|---:|---:|
| v3a-20m | linear | +0.460 [-0.12, +1.04] | +0.26 | +0.30 | +0.37 |
| v3a-20m | v4 | +4.820 [+4.05, +5.59] | +7.03 | +3.90 | +3.21 |
| v3a-20m | original | +0.972 [+0.25, +1.69] | +2.14 | +0.98 | +0.66 |
| v3a-20m | averaged | -0.275 [-1.12, +0.57] | -0.97 | -0.09 | -0.18 |
| v2 | linear | +0.225 [-0.66, +1.11] | +0.35 | +0.13 | +0.04 |
| v2 | v4 | +4.797 [+4.00, +5.59] | +9.99 | +3.89 | +2.93 |
| v2 | original | +1.340 [+0.26, +2.42] | +3.66 | +1.30 | +0.65 |
| v2 | averaged | -0.033 [-0.70, +0.64] | +1.03 | +0.12 | -0.28 |
| heuristic | linear | +0.127 [-0.50, +0.75] | +0.16 | +0.04 | +0.04 |
| heuristic | v4 | +3.103 [+2.47, +3.74] | +5.66 | +2.33 | +2.03 |
| heuristic | original | +2.409 [+1.62, +3.20] | +6.22 | +2.20 | +1.61 |
| heuristic | averaged | +0.430 [-0.05, +0.91] | +2.53 | +0.55 | +0.18 |

## 10M against V3-A

Training seeds 55, 56, 57, 58, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 76.08 | 23.56% | 68.24% |
| v3a-20m | v4 | 71.43 | 17.29% | 64.69% |
| v3a-20m | linear | 77.59 | 28.38% | 69.77% |
| v3a-20m | taper | 77.59 | 28.38% | 69.77% |
| v3a-20m | averaged | 77.89 | 26.83% | 69.77% |

## Middle trump / ace discard

| Seed | Model | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 55 | original | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 55 | v4 | 3C / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH |
| 55 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 55 | taper | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | original | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 56 | v4 | 3C / AH | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S |
| 56 | linear | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S |
| 56 | taper | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | original | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 57 | v4 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | linear | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 57 | taper | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | original | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 58 | v4 | 5S / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 58 | linear | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
| 58 | taper | 7H / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / AH |
