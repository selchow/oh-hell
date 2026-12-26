# Single-learner multicore simulation

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

Differences are four workers minus serial. Approximate 95% intervals use the four paired training seeds, conditional on the shared deals.

| Seed | serial min to 20M | four workers min to 20M | Time saved | Δ points 10M | Δ points 20M |
|---|---:|---:|---:|---:|---:|
| 55 | 97.1 | 83.6 | 13.9% | +0.96 | -0.04 |
| 56 | 99.2 | 83.0 | 16.3% | +0.30 | +0.13 |
| 57 | 90.3 | 81.1 | 10.2% | +0.42 | -0.31 |
| 58 | 97.4 | 81.3 | 16.5% | +0.27 | +0.12 |

Timing includes periodic checks (one trainer at a time). Both point columns use frozen V3-A opponents with separate deals at each budget.

| 20M opponents | serial points | four workers points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |
|---|---:|---:|---:|---:|---:|
| v3a-20m | 79.50 | 79.47 | -0.027 [-0.36, +0.30] | -0.27 | -0.04 |
| v2 | 77.48 | 77.39 | -0.088 [-0.46, +0.28] | -0.86 | -0.06 |
| heuristic | 74.72 | 74.91 | +0.182 [-0.06, +0.42] | +0.68 | +0.05 |

Exports requiring additional parity checks: 0.

Whole training commands averaged 96.10 vs 82.36 minutes (14.3% saved), including final updates and post-training checks.
