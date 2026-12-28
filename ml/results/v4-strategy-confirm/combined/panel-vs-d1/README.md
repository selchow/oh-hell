# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.67 | 75.86 | +2.81 | 29.69% | 70.82% | 31.17 |
| V3-A | B | 78.38 | 76.19 | +2.19 | 27.38% | 70.54% | 30.94 |
| Plain 60M | A | 75.35 | 78.04 | -2.69 | 20.45% | 68.02% | 28.74 |
| Plain 60M | B | 75.90 | 77.82 | -1.92 | 21.48% | 68.46% | 29.20 |
| Averaged 60M | A | 75.10 | 78.90 | -3.80 | 19.84% | 67.82% | 28.86 |
| Averaged 60M | B | 75.87 | 79.11 | -3.23 | 19.51% | 68.51% | 29.31 |
| V4.8 | A | 74.47 | 74.45 | +0.02 | 25.54% | 67.19% | 28.50 |
| V4.8 | B | 74.67 | 74.40 | +0.27 | 25.68% | 67.40% | 28.61 |
| Mixed | A | 75.24 | 69.78 | +5.46 | 28.25% | 67.91% | 28.84 |
| Mixed | B | 76.56 | 70.00 | +6.55 | 30.19% | 68.99% | 29.80 |
| Direct | A | 73.92 | 75.35 | -1.43 | 23.08% | 66.66% | 27.68 |
| Direct | B | 74.68 | 75.09 | -0.41 | 24.02% | 67.31% | 28.27 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.29 [-0.70, +1.28] | +0.62 [-0.52, +1.76] | +2.31 [-1.02, +5.64] | +0.28 [-0.56, +1.12] |
| Plain 60M | -0.55 [-1.58, +0.48] | -0.77 [-1.96, +0.43] | -1.02 [-4.09, +2.04] | -0.44 [-1.30, +0.43] |
| Averaged 60M | -0.77 [-1.74, +0.19] | -0.57 [-1.66, +0.53] | +0.33 [-2.63, +3.29] | -0.69 [-1.49, +0.12] |
| V4.8 | -0.20 [-1.19, +0.78] | -0.25 [-1.34, +0.83] | -0.14 [-3.23, +2.96] | -0.21 [-1.04, +0.62] |
| Mixed | -1.32 [-2.27, -0.36] | -1.09 [-2.19, +0.01] | -1.94 [-5.18, +1.29] | -1.08 [-1.89, -0.28] |
| Direct | -0.76 [-1.56, +0.04] | -1.01 [-2.08, +0.06] | -0.94 [-3.60, +1.73] | -0.65 [-1.33, +0.03] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-strategy-confirm/combined/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-strategy-confirm/combined/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
