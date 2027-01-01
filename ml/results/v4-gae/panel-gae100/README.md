# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.81 | 75.96 | +2.85 | 29.70% | 70.61% | 32.02 |
| V3-A | B | 79.52 | 76.14 | +3.38 | 30.36% | 71.22% | 32.33 |
| Plain 60M | A | 76.15 | 78.02 | -1.86 | 22.03% | 68.40% | 30.27 |
| Plain 60M | B | 77.35 | 78.05 | -0.71 | 24.54% | 69.39% | 30.97 |
| Averaged 60M | A | 76.25 | 78.93 | -2.68 | 19.20% | 68.53% | 30.01 |
| Averaged 60M | B | 76.95 | 78.94 | -1.99 | 20.14% | 69.11% | 30.43 |
| V4.8 | A | 74.19 | 74.43 | -0.24 | 23.34% | 66.64% | 28.89 |
| V4.8 | B | 75.18 | 74.40 | +0.78 | 26.02% | 67.45% | 29.37 |
| Mixed | A | 75.71 | 70.24 | +5.47 | 29.83% | 67.96% | 29.47 |
| Mixed | B | 77.06 | 70.28 | +6.78 | 32.24% | 69.06% | 30.62 |
| Direct | A | 75.42 | 76.53 | -1.11 | 22.64% | 67.83% | 29.47 |
| Direct | B | 76.32 | 76.23 | +0.10 | 24.66% | 68.59% | 30.14 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.71 [-1.31, -0.11] | -0.53 [-1.22, +0.15] | -0.65 [-2.86, +1.56] | -0.61 [-1.12, -0.10] |
| Plain 60M | -1.20 [-1.85, -0.54] | -1.16 [-1.92, -0.40] | -2.51 [-4.55, -0.47] | -0.98 [-1.53, -0.43] |
| Averaged 60M | -0.70 [-1.30, -0.11] | -0.69 [-1.36, -0.02] | -0.94 [-2.82, +0.94] | -0.58 [-1.07, -0.08] |
| V4.8 | -0.99 [-1.63, -0.35] | -1.02 [-1.76, -0.28] | -2.68 [-4.78, -0.59] | -0.81 [-1.34, -0.27] |
| Mixed | -1.36 [-2.01, -0.70] | -1.31 [-2.05, -0.57] | -2.41 [-4.53, -0.30] | -1.10 [-1.65, -0.55] |
| Direct | -0.90 [-1.40, -0.41] | -1.21 [-1.87, -0.54] | -2.02 [-3.88, -0.17] | -0.76 [-1.18, -0.33] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-gae/gae100/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-gae/gae100/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-gae/gae100/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-gae/gae100/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
