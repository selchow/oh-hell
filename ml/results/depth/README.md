# V3-A architecture comparison

[Seed 47](47.json) · [Seed 48](48.json) · [Seed 49](49.json) · [Seed 50](50.json)

Mean match points and paired differences from 2×384 at 20M. Approximate 95% intervals use four training seeds, conditional on the shared deals.

| Opponent | 2×384 | 3×384 | 4×384 | 5×384 | 3−2 | 4−2 | 5−2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| v3a-20m | 79.99 | 79.89 | 78.56 | 77.15 | -0.100 [-1.08, +0.87] | -1.428 [-2.79, -0.06] | -2.836 [-4.04, -1.63] |
| v2 | 78.37 | 78.38 | 76.58 | 75.33 | +0.003 [-2.89, +2.90] | -1.796 [-3.88, +0.29] | -3.042 [-5.27, -0.82] |
| heuristic | 74.82 | 75.24 | 74.21 | 73.31 | +0.416 [-1.23, +2.07] | -0.617 [-2.67, +1.44] | -1.508 [-4.12, +1.11] |

## Middle trump / ace discard

| Seed | Network | 2M | 5M | 10M | 15M | 20M |
|---|---|---|---|---|---|---|
| 47 | d2 | 3C / AH | 5S / 2S | 3C / AH | 7H / 2S | 7H / 2S |
| 47 | d3 | 5S / AH | 5S / 2S | 7H / 2S | 7H / 2S | 7H / AH |
| 47 | d4 | 3C / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / 2S |
| 47 | d5 | 7H / AH | 7H / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 48 | d2 | 3C / AH | 5S / AH | 3C / AH | 7H / 2S | 7H / 2S |
| 48 | d3 | 5S / 2S | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 48 | d4 | 5S / 2S | 7H / 2S | 7H / 2S | 7H / 2S | 7H / 2S |
| 48 | d5 | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S | 7H / AH |
| 49 | d2 | 5S / AH | 5S / AH | 3C / 2S | 3C / 2S | 7H / AH |
| 49 | d3 | 3C / AH | 3C / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 49 | d4 | 3C / AH | 7H / 2S | 7H / AH | 7H / AH | 7H / 2S |
| 49 | d5 | 5S / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S |
| 50 | d2 | 5S / AH | 3C / AH | 3C / AH | 5S / 2S | 5S / AH |
| 50 | d3 | 3C / 2S | 3C / 2S | 7H / 2S | 7H / AH | 7H / AH |
| 50 | d4 | 5S / 2S | 5S / 2S | 7H / AH | 7H / 2S | 7H / 2S |
| 50 | d5 | 7H / AH | 7H / AH | 7H / AH | 7H / 2S | 7H / 2S |
