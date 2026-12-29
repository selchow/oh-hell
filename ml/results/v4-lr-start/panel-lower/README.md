# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.70 | 76.18 | +4.52 | 32.65% | 72.50% | 31.66 |
| V3-A | B | 81.95 | 76.21 | +5.74 | 35.49% | 73.46% | 32.83 |
| Plain 60M | A | 76.87 | 78.07 | -1.20 | 22.68% | 69.24% | 29.38 |
| Plain 60M | B | 77.73 | 78.30 | -0.57 | 24.64% | 69.94% | 30.14 |
| Averaged 60M | A | 76.90 | 78.72 | -1.83 | 21.68% | 69.35% | 28.83 |
| Averaged 60M | B | 78.54 | 78.68 | -0.14 | 25.28% | 70.66% | 30.21 |
| V4.8 | A | 75.96 | 74.15 | +1.82 | 28.40% | 68.44% | 28.62 |
| V4.8 | B | 77.00 | 74.39 | +2.61 | 30.89% | 69.22% | 29.69 |
| Mixed | A | 76.44 | 70.13 | +6.31 | 32.08% | 68.86% | 28.92 |
| Mixed | B | 77.41 | 70.10 | +7.31 | 32.19% | 69.62% | 29.96 |
| Direct | A | 75.76 | 76.37 | -0.61 | 23.68% | 68.24% | 28.70 |
| Direct | B | 77.08 | 75.93 | +1.15 | 27.41% | 69.29% | 29.76 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.25 [-1.87, -0.63] | -1.22 [-1.93, -0.51] | -2.85 [-5.04, -0.65] | -0.96 [-1.48, -0.44] |
| Plain 60M | -0.86 [-1.50, -0.22] | -0.63 [-1.34, +0.09] | -1.95 [-3.99, +0.08] | -0.70 [-1.24, -0.16] |
| Averaged 60M | -1.64 [-2.29, -1.00] | -1.68 [-2.41, -0.95] | -3.59 [-5.60, -1.59] | -1.31 [-1.85, -0.77] |
| V4.8 | -1.04 [-1.67, -0.40] | -0.79 [-1.54, -0.04] | -2.49 [-4.54, -0.44] | -0.78 [-1.31, -0.25] |
| Mixed | -0.97 [-1.63, -0.32] | -1.01 [-1.73, -0.29] | -0.10 [-2.30, +2.09] | -0.76 [-1.31, -0.21] |
| Direct | -1.32 [-1.87, -0.77] | -1.76 [-2.50, -1.02] | -3.73 [-5.79, -1.67] | -1.04 [-1.51, -0.58] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-lr-start/lower/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-lr-start/lower/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-lr-start/lower/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-lr-start/lower/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
