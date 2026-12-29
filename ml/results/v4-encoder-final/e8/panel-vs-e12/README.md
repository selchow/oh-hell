# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.40 | 75.90 | +3.50 | 30.02% | 71.19% | 32.58 |
| V3-A | B | 79.30 | 75.91 | +3.39 | 30.95% | 71.15% | 32.42 |
| Plain 60M | A | 76.01 | 78.16 | -2.15 | 21.33% | 68.39% | 30.13 |
| Plain 60M | B | 76.00 | 78.15 | -2.15 | 22.53% | 68.43% | 29.95 |
| Averaged 60M | A | 75.81 | 78.87 | -3.05 | 20.90% | 68.22% | 29.72 |
| Averaged 60M | B | 76.22 | 78.99 | -2.77 | 20.43% | 68.62% | 29.87 |
| V4.8 | A | 75.55 | 74.21 | +1.34 | 27.95% | 68.04% | 28.98 |
| V4.8 | B | 75.85 | 74.08 | +1.77 | 27.52% | 68.31% | 29.25 |
| Mixed | A | 75.82 | 69.16 | +6.67 | 30.83% | 68.09% | 29.72 |
| Mixed | B | 76.45 | 69.27 | +7.19 | 32.24% | 68.66% | 30.22 |
| Direct | A | 76.10 | 75.82 | +0.29 | 24.39% | 68.54% | 29.24 |
| Direct | B | 76.38 | 75.73 | +0.65 | 25.17% | 68.80% | 29.57 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.09 [-0.46, +0.65] | +0.11 [-0.54, +0.75] | -0.92 [-2.89, +1.04] | +0.05 [-0.42, +0.51] |
| Plain 60M | +0.01 [-0.60, +0.62] | -0.00 [-0.69, +0.69] | -1.20 [-3.18, +0.79] | -0.04 [-0.55, +0.47] |
| Averaged 60M | -0.41 [-1.02, +0.20] | -0.28 [-1.00, +0.43] | +0.47 [-1.56, +2.50] | -0.40 [-0.91, +0.11] |
| V4.8 | -0.30 [-0.95, +0.35] | -0.44 [-1.21, +0.34] | +0.43 [-1.80, +2.67] | -0.27 [-0.81, +0.28] |
| Mixed | -0.63 [-1.27, +0.01] | -0.52 [-1.25, +0.20] | -1.41 [-3.50, +0.69] | -0.56 [-1.09, -0.03] |
| Direct | -0.27 [-0.80, +0.25] | -0.37 [-1.07, +0.33] | -0.78 [-2.68, +1.12] | -0.26 [-0.71, +0.18] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e8/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e8/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-final/e8/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-final/e8/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
