# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 76.43 | 76.11 | +0.32 | 25.04% | 69.21% | 29.75 |
| V3-A | B | 79.48 | 76.74 | +2.74 | 29.20% | 71.41% | 32.10 |
| Plain 60M | A | 72.87 | 78.15 | -5.28 | 16.41% | 66.16% | 27.24 |
| Plain 60M | B | 76.82 | 78.64 | -1.82 | 22.06% | 69.16% | 30.17 |
| Averaged 60M | A | 72.61 | 79.23 | -6.62 | 14.97% | 65.97% | 26.91 |
| Averaged 60M | B | 76.41 | 79.47 | -3.06 | 19.55% | 68.82% | 29.67 |
| V4.8 | A | 72.15 | 74.68 | -2.53 | 20.66% | 65.54% | 26.53 |
| V4.8 | B | 76.34 | 74.77 | +1.57 | 27.40% | 68.71% | 29.65 |
| Mixed | A | 72.78 | 70.50 | +2.28 | 23.67% | 66.03% | 27.26 |
| Mixed | B | 76.31 | 70.63 | +5.68 | 29.06% | 68.59% | 29.91 |
| Direct | A | 73.36 | 76.32 | -2.96 | 19.71% | 66.58% | 27.25 |
| Direct | B | 76.91 | 75.14 | +1.77 | 26.36% | 69.19% | 29.66 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -3.05 [-3.89, -2.21] | -2.42 [-3.35, -1.49] | -4.16 [-6.59, -1.72] | -2.19 [-2.90, -1.49] |
| Plain 60M | -3.95 [-4.72, -3.18] | -3.46 [-4.32, -2.59] | -5.65 [-7.89, -3.41] | -3.01 [-3.64, -2.37] |
| Averaged 60M | -3.80 [-4.63, -2.97] | -3.56 [-4.51, -2.61] | -4.58 [-6.72, -2.45] | -2.85 [-3.55, -2.16] |
| V4.8 | -4.19 [-5.08, -3.31] | -4.10 [-5.08, -3.12] | -6.74 [-9.08, -4.41] | -3.17 [-3.91, -2.43] |
| Mixed | -3.53 [-4.33, -2.73] | -3.40 [-4.30, -2.50] | -5.39 [-7.75, -3.03] | -2.56 [-3.23, -1.89] |
| Direct | -3.55 [-4.18, -2.92] | -4.73 [-5.57, -3.89] | -6.65 [-8.69, -4.61] | -2.61 [-3.15, -2.07] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-epochs/epochs4/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-epochs/epochs4/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-epochs/epochs4/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-epochs/epochs4/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
