# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.36 | 76.67 | +4.69 | 33.08% | 73.06% | 32.28 |
| V3-A | B | 81.95 | 76.21 | +5.74 | 35.49% | 73.46% | 32.83 |
| Plain 60M | A | 77.14 | 78.26 | -1.13 | 25.05% | 69.49% | 29.56 |
| Plain 60M | B | 77.73 | 78.30 | -0.57 | 24.64% | 69.94% | 30.14 |
| Averaged 60M | A | 77.65 | 78.63 | -0.98 | 24.05% | 69.97% | 29.46 |
| Averaged 60M | B | 78.54 | 78.68 | -0.14 | 25.28% | 70.66% | 30.21 |
| V4.8 | A | 76.64 | 74.38 | +2.27 | 30.71% | 68.98% | 29.35 |
| V4.8 | B | 77.00 | 74.39 | +2.61 | 30.89% | 69.22% | 29.69 |
| Mixed | A | 76.71 | 70.27 | +6.45 | 30.25% | 69.09% | 29.17 |
| Mixed | B | 77.41 | 70.10 | +7.31 | 32.19% | 69.62% | 29.96 |
| Direct | A | 76.40 | 76.42 | -0.03 | 25.05% | 68.80% | 29.16 |
| Direct | B | 77.06 | 76.20 | +0.86 | 26.79% | 69.28% | 29.82 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.59 [-1.22, +0.04] | -1.05 [-1.78, -0.32] | -2.41 [-4.59, -0.24] | -0.40 [-0.93, +0.13] |
| Plain 60M | -0.59 [-1.26, +0.07] | -0.56 [-1.29, +0.18] | +0.42 [-1.66, +2.50] | -0.45 [-1.00, +0.11] |
| Averaged 60M | -0.89 [-1.53, -0.24] | -0.83 [-1.58, -0.09] | -1.23 [-3.33, +0.87] | -0.69 [-1.23, -0.15] |
| V4.8 | -0.35 [-0.98, +0.28] | -0.34 [-1.08, +0.41] | -0.19 [-2.35, +1.97] | -0.24 [-0.77, +0.28] |
| Mixed | -0.70 [-1.37, -0.03] | -0.87 [-1.64, -0.09] | -1.94 [-4.17, +0.30] | -0.53 [-1.10, +0.03] |
| Direct | -0.67 [-1.22, -0.12] | -0.89 [-1.62, -0.15] | -1.74 [-3.69, +0.21] | -0.48 [-0.95, -0.02] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-lr-start/higher/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-lr-start/higher/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-lr-start/higher/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-lr-start/higher/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
