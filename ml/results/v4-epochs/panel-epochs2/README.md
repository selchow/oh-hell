# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 69.66 | 75.99 | -6.33 | 15.88% | 63.84% | 24.86 |
| V3-A | B | 79.48 | 76.74 | +2.74 | 29.20% | 71.41% | 32.10 |
| Plain 60M | A | 66.31 | 78.32 | -12.00 | 8.60% | 60.98% | 22.50 |
| Plain 60M | B | 76.82 | 78.64 | -1.82 | 22.06% | 69.16% | 30.17 |
| Averaged 60M | A | 66.35 | 79.47 | -13.11 | 7.11% | 61.05% | 22.45 |
| Averaged 60M | B | 76.41 | 79.47 | -3.06 | 19.55% | 68.82% | 29.67 |
| V4.8 | A | 65.49 | 75.27 | -9.77 | 11.61% | 60.24% | 21.98 |
| V4.8 | B | 76.34 | 74.77 | +1.57 | 27.40% | 68.71% | 29.65 |
| Mixed | A | 66.52 | 70.49 | -3.97 | 14.24% | 61.10% | 23.09 |
| Mixed | B | 76.31 | 70.63 | +5.68 | 29.06% | 68.59% | 29.91 |
| Direct | A | 66.47 | 76.40 | -9.93 | 11.33% | 61.11% | 22.42 |
| Direct | B | 76.49 | 73.05 | +3.44 | 29.45% | 68.85% | 29.08 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -9.82 [-11.00, -8.64] | -9.07 [-10.39, -7.75] | -13.32 [-16.42, -10.23] | -7.57 [-8.57, -6.57] |
| Plain 60M | -10.51 [-11.70, -9.32] | -10.18 [-11.51, -8.86] | -13.45 [-16.10, -10.81] | -8.18 [-9.19, -7.18] |
| Averaged 60M | -10.06 [-11.16, -8.97] | -10.05 [-11.27, -8.84] | -12.44 [-14.93, -9.95] | -7.77 [-8.70, -6.84] |
| V4.8 | -10.84 [-12.05, -9.63] | -11.34 [-12.75, -9.93] | -15.80 [-18.85, -12.75] | -8.47 [-9.49, -7.44] |
| Mixed | -9.79 [-10.82, -8.76] | -9.65 [-10.81, -8.49] | -14.82 [-17.71, -11.92] | -7.49 [-8.36, -6.62] |
| Direct | -10.03 [-10.88, -9.17] | -13.37 [-14.50, -12.23] | -18.12 [-20.32, -15.93] | -7.74 [-8.48, -7.01] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-epochs/epochs2/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-epochs/epochs2/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-epochs/epochs2/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-epochs/epochs2/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
