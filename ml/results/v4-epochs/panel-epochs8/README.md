# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.60 | 76.59 | +2.02 | 29.38% | 70.83% | 31.35 |
| V3-A | B | 79.48 | 76.74 | +2.74 | 29.20% | 71.41% | 32.10 |
| Plain 60M | A | 75.59 | 78.60 | -3.01 | 20.87% | 68.28% | 29.20 |
| Plain 60M | B | 76.82 | 78.64 | -1.82 | 22.06% | 69.16% | 30.17 |
| Averaged 60M | A | 74.83 | 79.56 | -4.73 | 16.55% | 67.64% | 28.29 |
| Averaged 60M | B | 76.41 | 79.47 | -3.06 | 19.55% | 68.82% | 29.67 |
| V4.8 | A | 74.73 | 74.66 | +0.07 | 23.80% | 67.49% | 28.55 |
| V4.8 | B | 76.34 | 74.77 | +1.57 | 27.40% | 68.71% | 29.65 |
| Mixed | A | 74.59 | 70.67 | +3.92 | 25.82% | 67.33% | 28.59 |
| Mixed | B | 76.31 | 70.63 | +5.68 | 29.06% | 68.59% | 29.91 |
| Direct | A | 75.66 | 76.62 | -0.96 | 22.85% | 68.32% | 28.85 |
| Direct | B | 77.08 | 76.15 | +0.94 | 26.29% | 69.36% | 29.74 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.87 [-1.51, -0.23] | -0.73 [-1.45, -0.00] | +0.17 [-1.99, +2.34] | -0.57 [-1.11, -0.03] |
| Plain 60M | -1.23 [-1.87, -0.60] | -1.19 [-1.92, -0.46] | -1.19 [-3.22, +0.84] | -0.89 [-1.41, -0.36] |
| Averaged 60M | -1.58 [-2.21, -0.96] | -1.67 [-2.36, -0.98] | -2.99 [-4.90, -1.09] | -1.19 [-1.71, -0.67] |
| V4.8 | -1.61 [-2.25, -0.97] | -1.50 [-2.24, -0.75] | -3.60 [-5.68, -1.52] | -1.22 [-1.75, -0.69] |
| Mixed | -1.72 [-2.36, -1.07] | -1.76 [-2.49, -1.02] | -3.24 [-5.22, -1.26] | -1.26 [-1.80, -0.72] |
| Direct | -1.42 [-1.94, -0.90] | -1.89 [-2.59, -1.20] | -3.44 [-5.19, -1.69] | -1.03 [-1.48, -0.59] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-epochs/epochs8/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-epochs/epochs8/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-epochs/epochs8/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-epochs/epochs8/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
