# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.39 | 76.56 | +2.84 | 30.61% | 71.32% | 32.54 |
| V3-A | B | 78.25 | 76.78 | +1.46 | 28.06% | 70.16% | 31.67 |
| Plain 60M | A | 75.18 | 78.53 | -3.35 | 20.45% | 67.83% | 29.05 |
| Plain 60M | B | 73.82 | 78.28 | -4.47 | 20.36% | 66.52% | 28.51 |
| Averaged 60M | A | 73.59 | 79.39 | -5.80 | 15.89% | 66.40% | 28.73 |
| Averaged 60M | B | 73.01 | 79.41 | -6.40 | 16.46% | 65.75% | 28.40 |
| V4.8 | A | 73.69 | 74.36 | -0.67 | 23.58% | 66.49% | 28.26 |
| V4.8 | B | 72.99 | 74.30 | -1.30 | 24.06% | 65.75% | 27.92 |
| Mixed | A | 74.91 | 69.94 | +4.98 | 29.06% | 67.51% | 29.26 |
| Mixed | B | 74.01 | 70.08 | +3.93 | 28.63% | 66.54% | 29.07 |
| Direct | A | 75.24 | 75.78 | -0.54 | 22.54% | 67.86% | 29.29 |
| Direct | B | 74.64 | 75.98 | -1.33 | 23.04% | 67.19% | 28.74 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +1.15 [+0.20, +2.09] | +1.37 [+0.29, +2.45] | +2.55 [-0.45, +5.56] | +1.17 [+0.37, +1.96] |
| Plain 60M | +1.36 [+0.47, +2.25] | +1.12 [+0.13, +2.11] | +0.09 [-2.61, +2.78] | +1.31 [+0.56, +2.06] |
| Averaged 60M | +0.58 [-0.41, +1.57] | +0.60 [-0.52, +1.71] | -0.57 [-3.13, +1.99] | +0.65 [-0.19, +1.48] |
| V4.8 | +0.70 [-0.28, +1.67] | +0.64 [-0.44, +1.71] | -0.49 [-3.37, +2.40] | +0.74 [-0.07, +1.55] |
| Mixed | +0.91 [-0.04, +1.86] | +1.05 [-0.02, +2.12] | +0.43 [-2.57, +3.44] | +0.97 [+0.17, +1.77] |
| Direct | +0.59 [-0.18, +1.36] | +0.79 [-0.23, +1.82] | -0.49 [-3.04, +2.05] | +0.67 [+0.02, +1.32] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-screen/e32x2/55/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-screen/e32x2/56/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx`
