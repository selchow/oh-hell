# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.05 | 76.86 | +2.19 | 29.58% | 70.96% | 32.49 |
| V3-A | B | 78.25 | 76.78 | +1.46 | 28.06% | 70.16% | 31.67 |
| Plain 60M | A | 75.56 | 78.66 | -3.10 | 19.90% | 68.07% | 29.48 |
| Plain 60M | B | 73.82 | 78.28 | -4.47 | 20.36% | 66.52% | 28.51 |
| Averaged 60M | A | 73.54 | 79.33 | -5.79 | 18.11% | 66.28% | 28.83 |
| Averaged 60M | B | 73.01 | 79.41 | -6.40 | 16.46% | 65.75% | 28.40 |
| V4.8 | A | 73.35 | 74.58 | -1.23 | 23.85% | 66.05% | 28.25 |
| V4.8 | B | 72.99 | 74.30 | -1.30 | 24.06% | 65.75% | 27.92 |
| Mixed | A | 74.40 | 70.24 | +4.17 | 26.53% | 66.96% | 29.25 |
| Mixed | B | 74.01 | 70.08 | +3.93 | 28.63% | 66.54% | 29.07 |
| Direct | A | 75.11 | 75.83 | -0.72 | 24.71% | 67.73% | 28.98 |
| Direct | B | 75.04 | 75.85 | -0.81 | 24.38% | 67.54% | 28.99 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.81 [-0.17, +1.79] | +0.73 [-0.38, +1.84] | +1.53 [-1.52, +4.57] | +0.80 [-0.02, +1.62] |
| Plain 60M | +1.74 [+0.82, +2.66] | +1.36 [+0.29, +2.44] | -0.47 [-3.50, +2.56] | +1.55 [+0.78, +2.32] |
| Averaged 60M | +0.52 [-0.46, +1.51] | +0.60 [-0.50, +1.71] | +1.65 [-1.08, +4.38] | +0.53 [-0.29, +1.36] |
| V4.8 | +0.35 [-0.59, +1.30] | +0.07 [-0.99, +1.13] | -0.21 [-3.14, +2.73] | +0.30 [-0.49, +1.09] |
| Mixed | +0.40 [-0.57, +1.37] | +0.24 [-0.87, +1.35] | -2.10 [-5.12, +0.92] | +0.42 [-0.39, +1.23] |
| Direct | +0.06 [-0.73, +0.86] | +0.08 [-0.98, +1.15] | +0.34 [-2.42, +3.10] | +0.19 [-0.48, +0.86] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-screen/e48x2/55/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-screen/e48x2/56/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx`
