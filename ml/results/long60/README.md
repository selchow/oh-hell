# Plain three vs residual five at 60M

[Seed 51](51.json) · [Seed 52](52.json)

Differences are residual five minus plain three. Per-seed intervals reflect deal variation only. Two training seeds give limited evidence about repeatability.

## Independent final comparison

| Opponents | Seed | Plain | Residual | Δ points [95%] | Δ win share (pp) | Δ points in 7–10 |
|---|---|---:|---:|---:|---:|---:|
| v3a-20m | 51 | 81.71 | 80.09 | -1.62 [-2.16, -1.08] | -2.56 | -1.20 |
| v3a-20m | 52 | 81.03 | 80.09 | -0.93 [-1.49, -0.38] | -2.22 | -0.64 |
| v3a-20m | Mean Δ | | | -1.28 | | |
| v2 | 51 | 79.41 | 78.85 | -0.55 [-1.14, +0.03] | -1.67 | -0.51 |
| v2 | 52 | 79.08 | 78.46 | -0.62 [-1.23, -0.00] | +0.63 | -0.36 |
| v2 | Mean Δ | | | -0.59 | | |
| heuristic | 51 | 76.36 | 76.10 | -0.26 [-0.86, +0.34] | -0.11 | -0.72 |
| heuristic | 52 | 75.71 | 75.41 | -0.30 [-0.90, +0.29] | +0.19 | -0.38 |
| heuristic | Mean Δ | | | -0.28 | | |

## Fixed deals against frozen V3-A

| Step | Seed | Plain | Residual | Δ points |
|---|---|---:|---:|---:|
| 20M | 51 | 80.47 | 78.04 | -2.43 |
| 30M | 51 | 80.91 | 79.24 | -1.67 |
| 40M | 51 | 81.48 | 79.87 | -1.61 |
| 50M | 51 | 81.61 | 80.19 | -1.42 |
| 60M | 51 | 82.45 | 79.54 | -2.91 |
| 20M | 52 | 79.46 | 78.24 | -1.22 |
| 30M | 52 | 81.35 | 80.23 | -1.13 |
| 40M | 52 | 80.78 | 79.98 | -0.80 |
| 50M | 52 | 82.15 | 80.87 | -1.28 |
| 60M | 52 | 82.26 | 81.00 | -1.26 |

## Middle trump / ace discard

| Seed | Network | 2M | 5M | 10M | 15M | 20M | 30M | 40M | 50M | 60M |
|---|---|---|---|---|---|---|---|---|---|---|
| 51 | plain3 | 5S / AH | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 51 | residual5 | 3C / 2S | 7H / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 52 | plain3 | 5S / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S | 7H / AH | 7H / AH |
| 52 | residual5 | 5S / 2S | 5S / AH | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / AH | 7H / AH |

## Export checks

The seed 52 residual 20M and 30M exports exceeded the standard synthetic batch tolerance. [Extra checks](parity52.json) found identical legal actions on 2,048 sampled game states per checkpoint. [Recovery](recover52.py) completed the same protocol. All 60M models passed the standard check.
