# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.33 | 75.67 | +4.66 | 31.35% | 71.99% | 31.92 |
| V3-A | B | 79.41 | 76.00 | +3.40 | 29.51% | 71.24% | 31.68 |
| Plain 60M | A | 77.87 | 78.22 | -0.35 | 23.89% | 70.08% | 29.45 |
| Plain 60M | B | 77.76 | 78.23 | -0.46 | 25.49% | 69.93% | 29.67 |
| Averaged 60M | A | 78.23 | 79.14 | -0.91 | 22.62% | 70.33% | 30.32 |
| Averaged 60M | B | 77.44 | 79.76 | -2.31 | 22.86% | 69.67% | 30.02 |
| V4.8 | A | 76.60 | 74.36 | +2.24 | 27.41% | 68.83% | 29.61 |
| V4.8 | B | 75.51 | 73.99 | +1.53 | 27.45% | 67.86% | 29.23 |
| Mixed | A | 77.16 | 69.64 | +7.52 | 31.39% | 69.32% | 29.84 |
| Mixed | B | 76.92 | 69.98 | +6.94 | 31.02% | 69.06% | 30.19 |
| Direct | A | 76.41 | 75.85 | +0.56 | 27.18% | 68.73% | 29.36 |
| Direct | B | 75.91 | 76.01 | -0.10 | 23.51% | 68.31% | 28.95 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.92 [+0.10, +1.75] | +1.26 [+0.30, +2.21] | +1.84 [-1.18, +4.86] | +0.75 [+0.06, +1.44] |
| Plain 60M | +0.10 [-0.83, +1.04] | +0.11 [-1.01, +1.22] | -1.60 [-4.83, +1.63] | +0.16 [-0.63, +0.94] |
| Averaged 60M | +0.79 [-0.11, +1.69] | +1.40 [+0.39, +2.42] | -0.24 [-2.94, +2.45] | +0.67 [-0.08, +1.42] |
| V4.8 | +1.09 [+0.21, +1.97] | +0.71 [-0.30, +1.73] | -0.03 [-3.02, +2.95] | +0.97 [+0.24, +1.70] |
| Mixed | +0.24 [-0.60, +1.08] | +0.58 [-0.39, +1.56] | +0.36 [-2.65, +3.38] | +0.26 [-0.44, +0.96] |
| Direct | +0.50 [-0.22, +1.22] | +0.67 [-0.29, +1.62] | +3.67 [+1.08, +6.26] | +0.42 [-0.19, +1.02] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
