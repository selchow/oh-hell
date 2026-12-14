# V3-A with a 20M training schedule

![Points per match for all eight checkpoints](curve.svg)

[Training log](train.log) · [Frozen baselines](baseline.json) · [Protocol](../../EVALUATION.md#v3-a-extended-schedule)

Scores use the same deals throughout. Swap columns use the named checkpoint in just one phase and V2 in the other. Blind hides the flags during inference. Miss rates refer to the full model.

## Three heuristics

Frozen V2 averaged 64.34 and original V3-A averaged 63.76.

| Steps | Full | Bidder only | Player only | Blind | Win share | Too many | Too few |
|---|---:|---:|---:|---:|---:|---:|---:|
| [1M](1M.json) | 61.28 | 63.61 | 62.12 | 61.73 | 31.63% | 24.21% | 20.03% |
| [2M](2M.json) | 62.81 | 64.04 | 63.23 | 63.10 | 35.03% | 24.32% | 18.57% |
| [4M](4M.json) | 63.30 | 63.86 | 64.03 | 63.39 | 34.98% | 22.85% | 19.67% |
| [6M](6M.json) | 65.81 | 63.86 | 65.72 | 65.62 | 38.47% | 22.44% | 18.04% |
| [8M](8M.json) | 68.38 | 64.02 | 68.49 | 67.99 | 44.42% | 20.47% | 17.89% |
| [10M](10M.json) | 68.01 | 63.30 | 69.16 | 67.80 | 43.80% | 19.24% | 19.52% |
| [15M](15M.json) | 71.22 | 63.40 | 71.46 | 70.75 | 50.73% | 17.62% | 18.54% |
| [20M](20M.json) | 71.42 | 63.66 | 71.97 | 71.66 | 50.28% | 16.98% | 19.04% |

Paired point differences with approximate 95% intervals over deals

- 20M minus original V3-A +7.67 [+6.43, +8.90]
- 20M minus V2 +7.08 [+5.91, +8.26]
- 20M minus blind -0.24 [-0.62, +0.15]
- 20M minus 2M +8.61 [+7.38, +9.84]
- 20M minus 10M +3.41 [+2.37, +4.46]
- 20M minus 15M +0.21 [-0.74, +1.15]

## Three V2 bots

Frozen V2 averaged 66.88 and original V3-A averaged 67.15.

| Steps | Full | Bidder only | Player only | Blind | Win share | Too many | Too few |
|---|---:|---:|---:|---:|---:|---:|---:|
| [1M](1M.json) | 64.12 | 65.76 | 64.74 | 64.20 | 18.90% | 26.37% | 15.30% |
| [2M](2M.json) | 65.65 | 66.72 | 66.11 | 65.68 | 24.25% | 26.94% | 13.36% |
| [4M](4M.json) | 67.71 | 67.01 | 68.18 | 68.01 | 25.82% | 25.15% | 13.46% |
| [6M](6M.json) | 69.63 | 67.18 | 68.71 | 69.73 | 29.77% | 25.37% | 11.62% |
| [8M](8M.json) | 71.45 | 66.90 | 70.58 | 72.07 | 30.80% | 23.64% | 11.84% |
| [10M](10M.json) | 73.02 | 66.90 | 71.71 | 73.18 | 36.87% | 22.26% | 12.01% |
| [15M](15M.json) | 73.94 | 67.42 | 72.72 | 74.05 | 36.38% | 20.92% | 12.63% |
| [20M](20M.json) | 75.94 | 67.72 | 74.31 | 75.96 | 40.37% | 20.04% | 11.86% |

Paired point differences with approximate 95% intervals over deals

- 20M minus original V3-A +8.79 [+7.62, +9.96]
- 20M minus V2 +9.06 [+7.93, +10.19]
- 20M minus blind -0.02 [-0.36, +0.33]
- 20M minus 2M +10.29 [+9.11, +11.47]
- 20M minus 10M +2.92 [+1.87, +3.96]
- 20M minus 15M +2.00 [+1.08, +2.92]

## Strategy checks

Each rollout forces the lead on the same 2,000 sampled deals. All seats then use that checkpoint. Compare leads within a row. Policy weight is a preference, separate from the observed make rate.

| Steps | Optimal opening bids / 2,652 | Ace puzzle | Preferred lead | Weight on 7♥ | Made with preferred | Made with 7♥ |
|---|---:|---|---|---:|---:|---:|
| 1M | 2556 | 2S | 5♠ | 0.022% | 46.60% | 67.15% |
| 2M | 2452 | 2S | 3♣ | 3.1e-06% | 47.25% | 68.80% |
| 4M | 2596 | 2S | 5♠ | 2.9e-08% | 48.25% | 66.00% |
| 6M | 2632 | 2S | 3♣ | 3.5e-09% | 51.55% | 71.20% |
| 8M | 2624 | AH | 3♣ | 4.7e-09% | 44.30% | 72.45% |
| 10M | 2592 | 2S | 3♣ | 1e-10% | 40.40% | 72.20% |
| 15M | 2608 | 2S | 5♠ | 1.5e-10% | 41.55% | 71.85% |
| 20M | 2600 | AH | 5♠ | 2.3e-09% | 41.80% | 72.15% |

A single seed measures one training trajectory. The learning rate decays over 20M steps. Repeated comparisons are exploratory and the intervals do not cover training randomness.
