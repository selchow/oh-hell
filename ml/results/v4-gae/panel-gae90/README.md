# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.51 | 76.34 | +3.17 | 30.54% | 71.22% | 32.22 |
| V3-A | B | 79.52 | 76.14 | +3.38 | 30.36% | 71.22% | 32.33 |
| Plain 60M | A | 76.45 | 77.98 | -1.53 | 22.25% | 68.69% | 29.92 |
| Plain 60M | B | 77.35 | 78.05 | -0.71 | 24.54% | 69.39% | 30.97 |
| Averaged 60M | A | 76.72 | 78.99 | -2.28 | 20.08% | 68.94% | 29.87 |
| Averaged 60M | B | 76.95 | 78.94 | -1.99 | 20.14% | 69.11% | 30.43 |
| V4.8 | A | 74.95 | 74.20 | +0.75 | 26.34% | 67.30% | 29.16 |
| V4.8 | B | 75.18 | 74.40 | +0.78 | 26.02% | 67.45% | 29.37 |
| Mixed | A | 75.97 | 70.14 | +5.84 | 31.18% | 68.19% | 29.61 |
| Mixed | B | 77.06 | 70.28 | +6.78 | 32.24% | 69.06% | 30.62 |
| Direct | A | 75.98 | 76.47 | -0.50 | 23.45% | 68.33% | 29.59 |
| Direct | B | 76.46 | 76.31 | +0.14 | 25.44% | 68.68% | 30.22 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.01 [-0.66, +0.64] | -0.21 [-0.93, +0.50] | +0.18 [-1.88, +2.25] | -0.01 [-0.55, +0.54] |
| Plain 60M | -0.89 [-1.56, -0.23] | -0.82 [-1.56, -0.08] | -2.29 [-4.28, -0.30] | -0.69 [-1.25, -0.14] |
| Averaged 60M | -0.23 [-0.87, +0.40] | -0.29 [-0.99, +0.41] | -0.06 [-2.05, +1.93] | -0.17 [-0.70, +0.37] |
| V4.8 | -0.23 [-0.86, +0.40] | -0.03 [-0.74, +0.67] | +0.32 [-1.84, +2.48] | -0.15 [-0.68, +0.38] |
| Mixed | -1.09 [-1.75, -0.43] | -0.95 [-1.68, -0.21] | -1.06 [-3.12, +1.00] | -0.87 [-1.42, -0.32] |
| Direct | -0.48 [-0.99, +0.04] | -0.64 [-1.33, +0.05] | -1.98 [-3.82, -0.15] | -0.35 [-0.78, +0.09] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-gae/gae90/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-gae/gae90/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-gae/gae90/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-gae/gae90/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
