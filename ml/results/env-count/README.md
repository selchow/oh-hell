# Eight vs 32 environments

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

Differences are 32 minus eight. Approximate 95% intervals use the four paired training seeds, conditional on the shared deals.

| Seed | 8 min to 20M | 32 min to 20M | Time saved | Δ points 10M | Δ points 20M |
|---|---:|---:|---:|---:|---:|
| 55 | 151.4 | 130.4 | 13.9% | +0.39 | +0.72 |
| 56 | 150.3 | 129.7 | 13.7% | +2.60 | +0.48 |
| 57 | 150.2 | 132.6 | 11.7% | -0.35 | +0.49 |
| 58 | 143.0 | 128.6 | 10.1% | -1.17 | -0.71 |

Timing includes periodic checks under concurrent load. Both point columns use frozen V3-A opponents with separate deals at each budget.

| 20M opponents | 8 points | 32 points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |
|---|---:|---:|---:|---:|---:|
| v3a-20m | 79.66 | 79.90 | +0.246 [-0.78, +1.27] | +0.75 | +0.20 |
| v2 | 77.45 | 77.84 | +0.385 [-0.93, +1.70] | +0.94 | +0.34 |
| heuristic | 74.54 | 74.98 | +0.438 [-0.71, +1.58] | +0.71 | +0.34 |

Exports requiring additional parity checks: 0.
