# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.86 | 76.06 | +2.80 | 29.08% | 70.74% | 31.46 |
| V3-A | B | 79.41 | 76.00 | +3.40 | 29.51% | 71.24% | 31.68 |
| Plain 60M | A | 77.33 | 78.03 | -0.70 | 23.96% | 69.57% | 29.53 |
| Plain 60M | B | 77.76 | 78.23 | -0.46 | 25.49% | 69.93% | 29.67 |
| Averaged 60M | A | 77.49 | 79.08 | -1.59 | 22.34% | 69.67% | 29.95 |
| Averaged 60M | B | 77.44 | 79.76 | -2.31 | 22.86% | 69.67% | 30.02 |
| V4.8 | A | 75.82 | 74.36 | +1.46 | 27.43% | 68.14% | 29.29 |
| V4.8 | B | 75.51 | 73.99 | +1.53 | 27.45% | 67.86% | 29.23 |
| Mixed | A | 76.66 | 70.08 | +6.58 | 30.99% | 68.84% | 29.82 |
| Mixed | B | 76.92 | 69.98 | +6.94 | 31.02% | 69.06% | 30.19 |
| Direct | A | 76.09 | 76.04 | +0.05 | 24.31% | 68.45% | 29.00 |
| Direct | B | 75.87 | 76.12 | -0.25 | 23.91% | 68.27% | 28.73 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.55 [-1.47, +0.37] | -0.60 [-1.65, +0.44] | -0.43 [-3.52, +2.65] | -0.50 [-1.27, +0.27] |
| Plain 60M | -0.43 [-1.34, +0.48] | -0.24 [-1.27, +0.80] | -1.53 [-4.56, +1.50] | -0.35 [-1.12, +0.41] |
| Averaged 60M | +0.04 [-0.92, +1.01] | +0.72 [-0.37, +1.81] | -0.52 [-3.36, +2.31] | +0.00 [-0.81, +0.81] |
| V4.8 | +0.31 [-0.57, +1.18] | -0.06 [-1.05, +0.93] | -0.02 [-2.95, +2.91] | +0.27 [-0.46, +1.00] |
| Mixed | -0.26 [-1.18, +0.66] | -0.36 [-1.38, +0.65] | -0.03 [-2.97, +2.90] | -0.22 [-0.99, +0.55] |
| Direct | +0.23 [-0.53, +0.98] | +0.30 [-0.71, +1.31] | +0.39 [-2.22, +3.00] | +0.18 [-0.47, +0.82] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e24x2/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e24x2/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
