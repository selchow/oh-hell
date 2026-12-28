# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.17 | 75.77 | +2.40 | 26.86% | 70.53% | 30.23 |
| V3-A | B | 80.33 | 75.67 | +4.66 | 31.35% | 71.99% | 31.92 |
| Plain 60M | A | 76.00 | 77.97 | -1.97 | 21.25% | 68.78% | 28.36 |
| Plain 60M | B | 77.87 | 78.22 | -0.35 | 23.89% | 70.08% | 29.45 |
| Averaged 60M | A | 75.09 | 79.14 | -4.05 | 18.23% | 67.98% | 27.88 |
| Averaged 60M | B | 78.23 | 79.14 | -0.91 | 22.62% | 70.33% | 30.32 |
| V4.8 | A | 74.20 | 73.89 | +0.31 | 24.27% | 67.11% | 27.72 |
| V4.8 | B | 76.60 | 74.36 | +2.24 | 27.41% | 68.83% | 29.61 |
| Mixed | A | 75.08 | 69.46 | +5.62 | 27.40% | 67.89% | 28.24 |
| Mixed | B | 77.16 | 69.64 | +7.52 | 31.39% | 69.32% | 29.84 |
| Direct | A | 74.87 | 75.91 | -1.04 | 22.36% | 67.74% | 28.03 |
| Direct | B | 76.07 | 75.51 | +0.56 | 26.14% | 68.46% | 29.14 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -2.16 [-3.11, -1.21] | -2.26 [-3.37, -1.15] | -4.50 [-7.58, -1.41] | -1.46 [-2.25, -0.67] |
| Plain 60M | -1.87 [-2.83, -0.91] | -1.62 [-2.74, -0.49] | -2.64 [-5.61, +0.34] | -1.30 [-2.11, -0.50] |
| Averaged 60M | -3.14 [-4.08, -2.20] | -3.14 [-4.22, -2.06] | -4.39 [-7.10, -1.69] | -2.35 [-3.14, -1.56] |
| V4.8 | -2.40 [-3.38, -1.42] | -1.93 [-3.03, -0.83] | -3.14 [-6.17, -0.12] | -1.72 [-2.54, -0.90] |
| Mixed | -2.09 [-3.00, -1.17] | -1.90 [-2.94, -0.86] | -3.99 [-7.00, -0.99] | -1.44 [-2.20, -0.67] |
| Direct | -1.20 [-1.97, -0.43] | -1.60 [-2.62, -0.57] | -3.78 [-6.35, -1.20] | -0.72 [-1.37, -0.07] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e16x2/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e16x2/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx`
