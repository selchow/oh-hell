# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.17 | 75.77 | +2.40 | 26.86% | 70.53% | 30.23 |
| V3-A | B | 79.41 | 76.00 | +3.40 | 29.51% | 71.24% | 31.68 |
| Plain 60M | A | 76.00 | 77.97 | -1.97 | 21.25% | 68.78% | 28.36 |
| Plain 60M | B | 77.76 | 78.23 | -0.46 | 25.49% | 69.93% | 29.67 |
| Averaged 60M | A | 75.09 | 79.14 | -4.05 | 18.23% | 67.98% | 27.88 |
| Averaged 60M | B | 77.44 | 79.76 | -2.31 | 22.86% | 69.67% | 30.02 |
| V4.8 | A | 74.20 | 73.89 | +0.31 | 24.27% | 67.11% | 27.72 |
| V4.8 | B | 75.51 | 73.99 | +1.53 | 27.45% | 67.86% | 29.23 |
| Mixed | A | 75.08 | 69.46 | +5.62 | 27.40% | 67.89% | 28.24 |
| Mixed | B | 76.92 | 69.98 | +6.94 | 31.02% | 69.06% | 30.19 |
| Direct | A | 74.71 | 75.94 | -1.23 | 21.17% | 67.61% | 27.86 |
| Direct | B | 75.98 | 75.52 | +0.46 | 26.12% | 68.35% | 28.98 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.24 [-2.17, -0.30] | -1.00 [-2.11, +0.10] | -2.66 [-5.91, +0.59] | -0.71 [-1.49, +0.08] |
| Plain 60M | -1.76 [-2.75, -0.78] | -1.51 [-2.63, -0.39] | -4.24 [-7.34, -1.13] | -1.15 [-1.97, -0.32] |
| Averaged 60M | -2.35 [-3.36, -1.35] | -1.74 [-2.88, -0.60] | -4.64 [-7.55, -1.72] | -1.69 [-2.53, -0.85] |
| V4.8 | -1.31 [-2.30, -0.32] | -1.22 [-2.35, -0.09] | -3.18 [-6.20, -0.15] | -0.75 [-1.58, +0.08] |
| Mixed | -1.84 [-2.77, -0.91] | -1.32 [-2.38, -0.25] | -3.63 [-6.65, -0.61] | -1.18 [-1.96, -0.40] |
| Direct | -1.27 [-2.03, -0.51] | -1.70 [-2.71, -0.68] | -4.95 [-7.58, -2.31] | -0.74 [-1.38, -0.10] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e16x2/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e16x2/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
