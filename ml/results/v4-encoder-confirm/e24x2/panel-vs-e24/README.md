# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.86 | 76.06 | +2.80 | 29.08% | 70.74% | 31.46 |
| V3-A | B | 80.02 | 76.34 | +3.68 | 30.36% | 71.79% | 32.04 |
| Plain 60M | A | 77.33 | 78.03 | -0.70 | 23.96% | 69.57% | 29.53 |
| Plain 60M | B | 77.82 | 78.41 | -0.59 | 23.66% | 70.02% | 29.88 |
| Averaged 60M | A | 77.49 | 79.08 | -1.59 | 22.34% | 69.67% | 29.95 |
| Averaged 60M | B | 77.25 | 79.15 | -1.90 | 23.37% | 69.55% | 29.64 |
| V4.8 | A | 75.82 | 74.36 | +1.46 | 27.43% | 68.14% | 29.29 |
| V4.8 | B | 76.04 | 74.15 | +1.89 | 28.39% | 68.33% | 29.54 |
| Mixed | A | 76.66 | 70.08 | +6.58 | 30.99% | 68.84% | 29.82 |
| Mixed | B | 77.38 | 69.70 | +7.68 | 31.30% | 69.51% | 30.09 |
| Direct | A | 77.08 | 76.16 | +0.93 | 26.45% | 69.27% | 29.71 |
| Direct | B | 76.58 | 76.33 | +0.25 | 24.24% | 68.86% | 29.60 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.17 [-2.16, -0.17] | -0.89 [-2.00, +0.23] | -1.28 [-4.51, +1.94] | -1.05 [-1.89, -0.22] |
| Plain 60M | -0.48 [-1.41, +0.45] | -0.11 [-1.22, +1.01] | +0.30 [-2.62, +3.21] | -0.45 [-1.23, +0.34] |
| Averaged 60M | +0.24 [-0.66, +1.14] | +0.31 [-0.70, +1.32] | -1.02 [-3.72, +1.67] | +0.11 [-0.64, +0.87] |
| V4.8 | -0.22 [-1.14, +0.70] | -0.43 [-1.49, +0.63] | -0.95 [-4.01, +2.10] | -0.20 [-0.97, +0.58] |
| Mixed | -0.72 [-1.64, +0.20] | -1.10 [-2.14, -0.07] | -0.31 [-3.44, +2.82] | -0.67 [-1.44, +0.10] |
| Direct | +0.51 [-0.26, +1.28] | +0.68 [-0.35, +1.71] | +2.21 [-0.45, +4.88] | +0.41 [-0.25, +1.06] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e24x2/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e24/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e24x2/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e24/56/model_20000000.onnx`
