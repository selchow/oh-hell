# V3-A architecture comparison

[Seed 43](43.json) · [Seed 44](44.json) · [Seed 45](45.json) · [Seed 46](46.json)

Mean match points and paired differences from 2×384 at 20M. Approximate 95% intervals use four training seeds, conditional on the shared deals.

| Opponent | 2×384 | 3×384 | 2×512 | Deep Δ | Wide Δ |
|---|---:|---:|---:|---:|---:|
| v3a-20m | 79.37 | 79.74 | 79.31 | +0.366 [-0.38, +1.11] | -0.064 [-0.97, +0.84] |
| v2 | 77.10 | 77.81 | 77.00 | +0.710 [-0.26, +1.68] | -0.095 [-1.32, +1.13] |
| heuristic | 73.36 | 74.80 | 73.26 | +1.440 [-0.11, +2.99] | -0.102 [-3.11, +2.90] |

## Middle trump / ace discard

| Seed | Network | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 43 | control | — | — | — | — | 3C / 2S |
| 43 | deep | 5S / AH | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 43 | wide | 3C / AH | 3C / AH | 3C / 2S | 5S / AH | 5S / AH |
| 44 | control | — | — | — | — | 3C / AH |
| 44 | deep | 3C / 2S | 3C / 2S | 3C / AH | 7H / AH | 7H / AH |
| 44 | wide | 5S / AH | 5S / 2S | 3C / AH | 5S / AH | 3C / 2S |
| 45 | control | — | — | — | — | 3C / 2S |
| 45 | deep | 3C / 2S | 5S / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 45 | wide | 3C / AH | 3C / 2S | 3C / 2S | 3C / 2S | 3C / 2S |
| 46 | control | — | — | — | — | 7H / AH |
| 46 | deep | 3C / 2S | 3C / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 46 | wide | 5S / AH | 5S / AH | 5S / AH | 3C / 2S | 3C / 2S |
