# Residual connections at 20M

Residual minus plain at equal depth. Approximate 95% intervals across four paired training seeds, conditional on shared deals. Win share changes are percentage points. Long rounds sum points for hand sizes 7–10.

| Layers | Opponents | Plain | Residual | Δ points [95%] | Δ win share | Δ long rounds |
|---|---|---:|---:|---:|---:|---:|
| 3 | v3a-20m | 78.90 | 79.13 | +0.224 [-1.50, +1.95] | -0.63 | +0.33 |
| 3 | v2 | 77.81 | 77.59 | -0.229 [-0.98, +0.52] | -0.78 | -0.16 |
| 3 | heuristic | 74.87 | 74.45 | -0.422 [-1.79, +0.95] | -3.90 | -0.30 |
| 4 | v3a-20m | 77.58 | 77.50 | -0.075 [-0.71, +0.55] | +0.54 | +0.06 |
| 4 | v2 | 76.32 | 76.54 | +0.225 [-0.54, +0.99] | +1.82 | +0.28 |
| 4 | heuristic | 74.07 | 74.25 | +0.176 [-0.90, +1.25] | +0.61 | +0.25 |
| 5 | v3a-20m | 76.47 | 77.31 | +0.840 [-0.46, +2.14] | +2.74 | +0.48 |
| 5 | v2 | 75.01 | 76.06 | +1.050 [-0.02, +2.12] | +2.06 | +0.78 |
| 5 | heuristic | 73.04 | 74.00 | +0.954 [-0.07, +1.98] | +1.53 | +0.74 |

## Middle trump / ace discard

| Pair | Network | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| [d3-47](d3-47.json) | plain | 5S / AH | 5S / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| [d3-47](d3-47.json) | residual | 5S / AH | 5S / AH | 7H / AH | 7H / AH | 7H / AH |
| [d3-48](d3-48.json) | plain | 5S / 2S | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S |
| [d3-48](d3-48.json) | residual | 5S / AH | 3C / 2S | 3C / AH | 3C / 2S | 5S / 2S |
| [d3-49](d3-49.json) | plain | 3C / AH | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S |
| [d3-49](d3-49.json) | residual | 3C / 2S | 5S / AH | 3C / AH | 3C / 2S | 3C / 2S |
| [d3-50](d3-50.json) | plain | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / AH |
| [d3-50](d3-50.json) | residual | 3C / 2S | 3C / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| [d4-47](d4-47.json) | plain | 3C / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| [d4-47](d4-47.json) | residual | 5S / 2S | 7H / AH | 7H / 2S | 7H / AH | 7H / 2S |
| [d4-48](d4-48.json) | plain | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| [d4-48](d4-48.json) | residual | 5S / 2S | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| [d4-49](d4-49.json) | plain | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
| [d4-49](d4-49.json) | residual | 3C / 2S | 7H / AH | 7H / 2S | 7H / AH | 7H / 2S |
| [d4-50](d4-50.json) | plain | 5S / 2S | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| [d4-50](d4-50.json) | residual | 5S / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| [d5-47](d5-47.json) | plain | 7H / AH | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| [d5-47](d5-47.json) | residual | 5S / AH | 5S / AH | 7H / 2S | 7H / AH | 7H / 2S |
| [d5-48](d5-48.json) | plain | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH |
| [d5-48](d5-48.json) | residual | 3C / AH | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |
| [d5-49](d5-49.json) | plain | 5S / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S |
| [d5-49](d5-49.json) | residual | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
| [d5-50](d5-50.json) | plain | 7H / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S |
| [d5-50](d5-50.json) | residual | 3C / 2S | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
