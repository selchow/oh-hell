# Batched opponent inference at 32 environments

[Seed 55](55.json) · [Seed 56](56.json) · [Seed 57](57.json) · [Seed 58](58.json)

Differences are batched minus serial. Approximate 95% intervals use the four paired training seeds, conditional on the shared deals.

| Seed | serial min to 20M | batched min to 20M | Time saved | Δ points 10M | Δ points 20M |
|---|---:|---:|---:|---:|---:|
| 55 | 130.4 | 128.9 | 1.1% | -0.30 | -1.49 |
| 56 | 129.7 | 129.0 | 0.6% | +0.65 | -0.18 |
| 57 | 132.6 | 129.2 | 2.6% | +0.03 | -1.07 |
| 58 | 128.6 | 128.0 | 0.5% | +0.24 | +0.58 |

Timing includes periodic checks under concurrent load. Both point columns use frozen V3-A opponents with separate deals at each budget.

| 20M opponents | serial points | batched points | Δ points [95%] | Δ win share (pp) | Δ points 7–10 |
|---|---:|---:|---:|---:|---:|
| v3a-20m | 80.13 | 79.59 | -0.541 [-2.02, +0.93] | -1.25 | -0.50 |
| v2 | 77.91 | 77.54 | -0.372 [-0.81, +0.07] | -1.09 | -0.39 |
| heuristic | 75.59 | 75.38 | -0.208 [-0.68, +0.26] | -0.74 | -0.16 |

Exports requiring additional parity checks: 0.

Serial times use prior runs with mixed worker loads. See the [alternating single-trainer benchmark](../opponent-batches.jsonl) for a controlled speed comparison.
