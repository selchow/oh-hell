# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.06 | 76.09 | +4.97 | 33.83% | 72.66% | 32.69 |
| V3-A | B | 82.18 | 75.97 | +6.21 | 37.09% | 73.59% | 33.63 |
| Plain 60M | A | 77.55 | 77.99 | -0.44 | 23.24% | 69.72% | 30.10 |
| Plain 60M | B | 77.82 | 77.60 | +0.22 | 24.12% | 69.98% | 30.33 |
| Averaged 60M | A | 78.06 | 79.44 | -1.39 | 22.43% | 70.15% | 30.43 |
| Averaged 60M | B | 78.01 | 79.19 | -1.18 | 22.80% | 70.10% | 30.38 |
| V4.8 | A | 75.62 | 74.19 | +1.42 | 27.23% | 67.99% | 28.71 |
| V4.8 | B | 76.21 | 74.04 | +2.16 | 30.03% | 68.52% | 29.08 |
| Mixed | A | 77.17 | 70.09 | +7.09 | 33.89% | 69.33% | 29.84 |
| Mixed | B | 77.85 | 70.06 | +7.78 | 33.58% | 69.91% | 30.20 |
| Direct | A | 76.43 | 76.14 | +0.29 | 24.96% | 68.72% | 29.15 |
| Direct | B | 76.94 | 75.97 | +0.97 | 27.20% | 69.18% | 29.28 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.12 [-1.70, -0.53] | -1.24 [-1.88, -0.59] | -3.26 [-5.42, -1.11] | -0.93 [-1.42, -0.44] |
| Plain 60M | -0.27 [-0.89, +0.34] | -0.66 [-1.35, +0.03] | -0.89 [-2.90, +1.13] | -0.26 [-0.77, +0.26] |
| Averaged 60M | +0.04 [-0.59, +0.68] | -0.21 [-0.93, +0.50] | -0.37 [-2.20, +1.45] | +0.04 [-0.49, +0.58] |
| V4.8 | -0.59 [-1.25, +0.07] | -0.74 [-1.49, +0.01] | -2.80 [-5.08, -0.53] | -0.53 [-1.08, +0.03] |
| Mixed | -0.67 [-1.29, -0.06] | -0.70 [-1.40, +0.01] | +0.31 [-1.82, +2.44] | -0.58 [-1.09, -0.07] |
| Direct | -0.51 [-1.00, -0.02] | -0.68 [-1.33, -0.03] | -2.24 [-4.01, -0.48] | -0.46 [-0.88, -0.05] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-lr-tail/moderate/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-lr-tail/moderate/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-lr-tail/moderate/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-lr-tail/moderate/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
