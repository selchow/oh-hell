# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.82 | 76.06 | +3.76 | 33.26% | 71.72% | 31.47 |
| V3-A | B | 79.92 | 76.02 | +3.90 | 33.40% | 71.74% | 31.62 |
| Plain 60M | A | 76.94 | 77.76 | -0.81 | 22.78% | 69.36% | 29.30 |
| Plain 60M | B | 77.47 | 77.73 | -0.26 | 23.97% | 69.72% | 30.00 |
| Averaged 60M | A | 77.17 | 78.38 | -1.21 | 22.03% | 69.53% | 29.49 |
| Averaged 60M | B | 77.40 | 78.66 | -1.26 | 22.54% | 69.66% | 29.83 |
| V4.8 | A | 75.76 | 73.88 | +1.89 | 28.86% | 68.27% | 28.57 |
| V4.8 | B | 76.38 | 73.94 | +2.44 | 29.52% | 68.74% | 29.07 |
| Mixed | A | 76.27 | 69.68 | +6.59 | 29.70% | 68.70% | 28.91 |
| Mixed | B | 76.87 | 69.68 | +7.19 | 30.79% | 69.12% | 29.43 |
| Direct | A | 75.44 | 75.88 | -0.44 | 24.72% | 68.00% | 28.57 |
| Direct | B | 75.99 | 75.70 | +0.28 | 25.79% | 68.35% | 29.25 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.10 [-0.74, +0.54] | -0.14 [-0.91, +0.62] | -0.15 [-2.22, +1.93] | -0.02 [-0.55, +0.51] |
| Plain 60M | -0.52 [-1.15, +0.10] | -0.55 [-1.28, +0.18] | -1.19 [-3.36, +0.98] | -0.36 [-0.89, +0.17] |
| Averaged 60M | -0.23 [-0.89, +0.43] | +0.05 [-0.69, +0.79] | -0.51 [-2.55, +1.54] | -0.13 [-0.68, +0.43] |
| V4.8 | -0.62 [-1.27, +0.04] | -0.55 [-1.30, +0.20] | -0.66 [-2.81, +1.49] | -0.47 [-1.01, +0.08] |
| Mixed | -0.61 [-1.23, +0.01] | -0.60 [-1.29, +0.09] | -1.09 [-3.26, +1.08] | -0.42 [-0.94, +0.10] |
| Direct | -0.55 [-1.08, -0.01] | -0.73 [-1.44, -0.02] | -1.06 [-2.85, +0.73] | -0.36 [-0.81, +0.09] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-boundary/e16/57/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-boundary/e16/58/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/58/model_20000000.onnx`
