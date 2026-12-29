# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.40 | 75.90 | +3.50 | 30.02% | 71.19% | 32.58 |
| V3-A | B | 78.75 | 76.03 | +2.72 | 30.66% | 70.77% | 32.00 |
| Plain 60M | A | 76.01 | 78.16 | -2.15 | 21.33% | 68.39% | 30.13 |
| Plain 60M | B | 75.23 | 78.03 | -2.80 | 20.33% | 67.83% | 29.30 |
| Averaged 60M | A | 75.81 | 78.87 | -3.05 | 20.90% | 68.22% | 29.72 |
| Averaged 60M | B | 74.68 | 79.14 | -4.46 | 17.73% | 67.40% | 28.47 |
| V4.8 | A | 75.55 | 74.21 | +1.34 | 27.95% | 68.04% | 28.98 |
| V4.8 | B | 74.72 | 74.17 | +0.55 | 26.20% | 67.45% | 28.20 |
| Mixed | A | 75.82 | 69.16 | +6.67 | 30.83% | 68.09% | 29.72 |
| Mixed | B | 75.46 | 69.29 | +6.18 | 29.88% | 67.91% | 29.26 |
| Direct | A | 76.63 | 75.64 | +0.99 | 25.24% | 68.99% | 29.75 |
| Direct | B | 75.57 | 75.99 | -0.42 | 23.38% | 68.18% | 28.90 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.64 [+0.02, +1.26] | +0.77 [+0.08, +1.46] | -0.64 [-2.77, +1.49] | +0.42 [-0.10, +0.94] |
| Plain 60M | +0.79 [+0.13, +1.44] | +0.65 [-0.08, +1.39] | +1.00 [-0.95, +2.95] | +0.56 [+0.02, +1.10] |
| Averaged 60M | +1.13 [+0.47, +1.80] | +1.41 [+0.67, +2.14] | +3.17 [+1.36, +4.97] | +0.82 [+0.27, +1.38] |
| V4.8 | +0.83 [+0.20, +1.45] | +0.79 [+0.08, +1.49] | +1.75 [-0.29, +3.79] | +0.59 [+0.06, +1.11] |
| Mixed | +0.36 [-0.30, +1.02] | +0.49 [-0.25, +1.22] | +0.95 [-1.22, +3.13] | +0.18 [-0.37, +0.74] |
| Direct | +1.06 [+0.55, +1.57] | +1.41 [+0.73, +2.09] | +1.86 [+0.08, +3.64] | +0.81 [+0.38, +1.24] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e8/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e8/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-final/e8/57/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e16/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-final/e8/58/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e16/58/model_20000000.onnx`
