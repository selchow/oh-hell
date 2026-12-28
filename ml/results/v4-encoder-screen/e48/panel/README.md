# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.54 | 76.82 | +1.71 | 28.11% | 70.47% | 31.82 |
| V3-A | B | 78.25 | 76.78 | +1.46 | 28.06% | 70.16% | 31.67 |
| Plain 60M | A | 75.39 | 78.94 | -3.55 | 19.43% | 67.90% | 29.76 |
| Plain 60M | B | 73.82 | 78.28 | -4.47 | 20.36% | 66.52% | 28.51 |
| Averaged 60M | A | 74.56 | 79.03 | -4.48 | 18.42% | 67.09% | 29.44 |
| Averaged 60M | B | 73.01 | 79.41 | -6.40 | 16.46% | 65.75% | 28.40 |
| V4.8 | A | 73.81 | 74.14 | -0.33 | 25.23% | 66.46% | 28.64 |
| V4.8 | B | 72.99 | 74.30 | -1.30 | 24.06% | 65.75% | 27.92 |
| Mixed | A | 75.18 | 70.13 | +5.05 | 29.67% | 67.61% | 29.58 |
| Mixed | B | 74.01 | 70.08 | +3.93 | 28.63% | 66.54% | 29.07 |
| Direct | A | 75.48 | 75.72 | -0.23 | 23.60% | 67.95% | 29.38 |
| Direct | B | 74.71 | 75.97 | -1.26 | 23.33% | 67.25% | 28.81 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.29 [-0.64, +1.22] | +0.25 [-0.79, +1.29] | +0.05 [-2.94, +3.04] | +0.31 [-0.46, +1.09] |
| Plain 60M | +1.57 [+0.61, +2.54] | +0.92 [-0.15, +1.98] | -0.94 [-3.96, +2.08] | +1.38 [+0.57, +2.18] |
| Averaged 60M | +1.54 [+0.58, +2.50] | +1.92 [+0.84, +3.01] | +1.96 [-0.68, +4.61] | +1.34 [+0.54, +2.15] |
| V4.8 | +0.81 [-0.18, +1.81] | +0.97 [-0.11, +2.06] | +1.16 [-2.02, +4.34] | +0.71 [-0.12, +1.54] |
| Mixed | +1.18 [+0.27, +2.09] | +1.12 [+0.08, +2.16] | +1.04 [-2.11, +4.20] | +1.07 [+0.32, +1.83] |
| Direct | +0.77 [-0.01, +1.55] | +1.03 [-0.01, +2.06] | +0.27 [-2.36, +2.90] | +0.70 [+0.05, +1.36] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-screen/e48/55/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-screen/e48/56/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx`
