# Plain depth at 60M

Differences are relative to three layers on shared deals. Intervals cover deal variation only. Two seeds give limited evidence about repeatability.


## Final match outcomes

Training seed 63. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | 3 layers | 81.82 | 34.18% | 73.03% |
| v3a-20m | 4 layers | 81.38 | 32.11% | 72.70% |
| v3a-20m | 5 layers | 80.58 | 31.03% | 71.96% |
| v2 | 3 layers | 80.23 | 52.09% | 71.68% |
| v2 | 4 layers | 78.96 | 48.91% | 70.70% |
| v2 | 5 layers | 78.28 | 48.21% | 70.08% |
| heuristic | 3 layers | 76.91 | 63.28% | 68.54% |
| heuristic | 4 layers | 75.70 | 60.43% | 67.55% |
| heuristic | 5 layers | 75.59 | 60.55% | 67.45% |

## [Seed 63](63.json)

### Independent 60M matches

| Opponent | Depth | Training hours | Points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |
|---|---:|---:|---:|---:|---:|---:|
| v3a-20m | d3 | 3.89 | 81.82 | +0.00 [+0.00, +0.00] | +0.00 | +0.00 |
| v3a-20m | d4 | 4.81 | 81.38 | -0.44 [-1.00, +0.12] | -2.07 | -0.15 |
| v3a-20m | d5 | 5.64 | 80.58 | -1.24 [-1.81, -0.68] | -3.15 | -0.47 |
| v2 | d3 | 3.89 | 80.23 | +0.00 [+0.00, +0.00] | +0.00 | +0.00 |
| v2 | d4 | 4.81 | 78.96 | -1.26 [-1.85, -0.68] | -3.18 | -0.86 |
| v2 | d5 | 5.64 | 78.28 | -1.94 [-2.55, -1.33] | -3.88 | -1.35 |
| heuristic | d3 | 3.89 | 76.91 | +0.00 [+0.00, +0.00] | +0.00 | +0.00 |
| heuristic | d4 | 4.81 | 75.70 | -1.21 [-1.79, -0.63] | -2.85 | -0.70 |
| heuristic | d5 | 5.64 | 75.59 | -1.32 [-1.92, -0.72] | -2.73 | -0.69 |

### Fixed V3-A deals and puzzle choices

| Steps | Depth | Points | Win share | Bid accuracy | Middle trump | Ace discard |
|---|---|---:|---:|---:|---|---|
| 2M | d3 | 67.79 | 11.65% | 61.30% | 3C | AH |
| 2M | d4 | 68.05 | 13.48% | 61.56% | 7H | AH |
| 2M | d5 | 67.05 | 10.25% | 60.77% | 3C | 2S |
| 5M | d3 | 71.65 | 15.35% | 64.63% | 3C | AH |
| 5M | d4 | 71.98 | 17.28% | 65.01% | 7H | AH |
| 5M | d5 | 69.66 | 14.78% | 63.14% | 7H | 2S |
| 10M | d3 | 75.35 | 23.58% | 67.88% | 7H | AH |
| 10M | d4 | 74.20 | 19.70% | 66.80% | 7H | AH |
| 10M | d5 | 72.30 | 17.60% | 65.31% | 7H | 2S |
| 15M | d3 | 78.34 | 26.25% | 70.36% | 7H | 2S |
| 15M | d4 | 75.87 | 23.80% | 68.39% | 7H | AH |
| 15M | d5 | 74.49 | 21.10% | 67.28% | 7H | 2S |
| 20M | d3 | 79.87 | 28.95% | 71.55% | 7H | 2S |
| 20M | d4 | 78.44 | 28.18% | 70.25% | 7H | 2S |
| 20M | d5 | 76.88 | 25.18% | 69.10% | 7H | 2S |
| 30M | d3 | 80.61 | 30.33% | 72.00% | 7H | 2S |
| 30M | d4 | 80.62 | 31.02% | 72.04% | 7H | AH |
| 30M | d5 | 78.79 | 29.15% | 70.62% | 7H | 2S |
| 40M | d3 | 81.15 | 30.98% | 72.52% | 7H | 2S |
| 40M | d4 | 80.67 | 31.52% | 71.99% | 7H | AH |
| 40M | d5 | 79.06 | 28.78% | 70.84% | 7H | 2S |
| 50M | d3 | 81.21 | 31.68% | 72.54% | 7H | 2S |
| 50M | d4 | 81.00 | 31.26% | 72.41% | 7H | AH |
| 50M | d5 | 80.10 | 28.70% | 71.62% | 7H | 2S |
| 60M | d3 | 81.80 | 31.43% | 72.97% | 7H | 2S |
| 60M | d4 | 81.22 | 32.74% | 72.56% | 7H | AH |
| 60M | d5 | 80.64 | 31.05% | 72.00% | 7H | 2S |

Exports requiring extra parity checks: 0
