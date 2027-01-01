# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.03 | 76.62 | +4.41 | 32.82% | 72.91% | 32.62 |
| V3-A | B | 81.38 | 76.80 | +4.58 | 33.26% | 73.07% | 33.14 |
| Plain 60M | A | 77.16 | 78.23 | -1.07 | 22.98% | 69.66% | 29.53 |
| Plain 60M | B | 77.84 | 78.25 | -0.41 | 24.00% | 70.10% | 30.26 |
| Averaged 60M | A | 77.22 | 79.03 | -1.81 | 21.48% | 69.70% | 29.55 |
| Averaged 60M | B | 78.32 | 79.07 | -0.75 | 24.41% | 70.52% | 30.51 |
| V4.8 | A | 75.34 | 74.55 | +0.79 | 26.41% | 68.03% | 28.83 |
| V4.8 | B | 76.51 | 74.51 | +2.00 | 27.34% | 68.89% | 29.91 |
| Mixed | A | 76.78 | 69.90 | +6.88 | 31.35% | 69.20% | 29.93 |
| Mixed | B | 77.60 | 69.81 | +7.78 | 33.33% | 69.74% | 30.54 |
| Direct | A | 75.90 | 76.10 | -0.20 | 23.81% | 68.51% | 28.97 |
| Direct | B | 76.67 | 75.85 | +0.82 | 25.86% | 69.03% | 29.77 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.34 [-0.90, +0.21] | -0.17 [-0.82, +0.48] | -0.44 [-2.73, +1.84] | -0.16 [-0.63, +0.31] |
| Plain 60M | -0.68 [-1.30, -0.06] | -0.66 [-1.37, +0.04] | -1.02 [-2.90, +0.85] | -0.44 [-0.96, +0.08] |
| Averaged 60M | -1.11 [-1.73, -0.48] | -1.06 [-1.77, -0.35] | -2.93 [-5.09, -0.76] | -0.81 [-1.33, -0.29] |
| V4.8 | -1.17 [-1.82, -0.52] | -1.21 [-1.93, -0.50] | -0.93 [-3.18, +1.32] | -0.86 [-1.41, -0.32] |
| Mixed | -0.81 [-1.43, -0.20] | -0.90 [-1.61, -0.20] | -1.99 [-4.28, +0.31] | -0.54 [-1.05, -0.03] |
| Direct | -0.77 [-1.27, -0.28] | -1.03 [-1.69, -0.37] | -2.05 [-3.92, -0.18] | -0.52 [-0.94, -0.10] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-grad-cap/cap1/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-grad-cap/cap1/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-grad-cap/cap1/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-grad-cap/cap1/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
