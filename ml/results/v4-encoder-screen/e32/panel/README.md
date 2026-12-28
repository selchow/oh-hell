# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.29 | 76.79 | +2.49 | 29.05% | 71.06% | 32.30 |
| V3-A | B | 78.25 | 76.78 | +1.46 | 28.06% | 70.16% | 31.67 |
| Plain 60M | A | 74.46 | 78.49 | -4.04 | 21.34% | 67.14% | 29.05 |
| Plain 60M | B | 73.82 | 78.28 | -4.47 | 20.36% | 66.52% | 28.51 |
| Averaged 60M | A | 74.19 | 79.26 | -5.08 | 18.40% | 66.73% | 29.31 |
| Averaged 60M | B | 73.01 | 79.41 | -6.40 | 16.46% | 65.75% | 28.40 |
| V4.8 | A | 73.60 | 74.52 | -0.93 | 23.77% | 66.24% | 28.61 |
| V4.8 | B | 72.99 | 74.30 | -1.30 | 24.06% | 65.75% | 27.92 |
| Mixed | A | 75.21 | 70.25 | +4.96 | 29.17% | 67.59% | 29.79 |
| Mixed | B | 74.01 | 70.08 | +3.93 | 28.63% | 66.54% | 29.07 |
| Direct | A | 75.72 | 75.72 | -0.00 | 23.28% | 68.14% | 29.57 |
| Direct | B | 74.71 | 76.06 | -1.34 | 23.52% | 67.29% | 28.79 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +1.04 [+0.11, +1.97] | +1.03 [+0.00, +2.06] | +0.99 [-1.86, +3.84] | +0.91 [+0.14, +1.68] |
| Plain 60M | +0.64 [-0.27, +1.55] | +0.43 [-0.60, +1.46] | +0.97 [-1.84, +3.79] | +0.61 [-0.15, +1.38] |
| Averaged 60M | +1.17 [+0.22, +2.13] | +1.32 [+0.25, +2.39] | +1.94 [-0.65, +4.54] | +0.98 [+0.18, +1.78] |
| V4.8 | +0.60 [-0.32, +1.53] | +0.38 [-0.68, +1.43] | -0.30 [-3.23, +2.64] | +0.49 [-0.29, +1.27] |
| Mixed | +1.21 [+0.32, +2.10] | +1.03 [-0.01, +2.08] | +0.54 [-2.58, +3.66] | +1.05 [+0.31, +1.79] |
| Direct | +1.00 [+0.29, +1.72] | +1.34 [+0.39, +2.29] | -0.24 [-2.78, +2.29] | +0.85 [+0.24, +1.45] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx`
