# Paired match results

960 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.16 | 76.24 | +3.92 | 31.02% | 71.99% | 32.29 |
| V3-A | B | 80.42 | 76.12 | +4.30 | 31.83% | 72.12% | 32.58 |
| Plain 60M | A | 77.16 | 77.80 | -0.64 | 22.99% | 69.54% | 29.71 |
| Plain 60M | B | 77.43 | 77.74 | -0.31 | 23.34% | 69.71% | 30.15 |
| Averaged 60M | A | 76.55 | 78.94 | -2.38 | 20.97% | 68.99% | 29.38 |
| Averaged 60M | B | 77.60 | 78.87 | -1.27 | 22.60% | 69.80% | 30.50 |
| V4.8 | A | 75.97 | 74.73 | +1.24 | 26.35% | 68.45% | 29.16 |
| V4.8 | B | 76.60 | 74.59 | +2.02 | 27.61% | 68.90% | 29.85 |
| Mixed | A | 76.68 | 70.00 | +6.69 | 31.29% | 69.05% | 29.38 |
| Mixed | B | 77.12 | 69.98 | +7.14 | 33.28% | 69.32% | 29.97 |
| Direct | A | 75.75 | 76.40 | -0.65 | 23.97% | 68.26% | 28.85 |
| Direct | B | 76.51 | 76.15 | +0.36 | 24.14% | 68.82% | 29.56 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.27 [-0.70, +0.16] | -0.38 [-0.88, +0.12] | -0.80 [-2.37, +0.77] | -0.13 [-0.49, +0.23] |
| Plain 60M | -0.27 [-0.70, +0.17] | -0.34 [-0.83, +0.16] | -0.34 [-1.75, +1.06] | -0.17 [-0.54, +0.20] |
| Averaged 60M | -1.05 [-1.48, -0.61] | -1.12 [-1.60, -0.63] | -1.63 [-3.01, -0.24] | -0.81 [-1.18, -0.44] |
| V4.8 | -0.63 [-1.09, -0.18] | -0.78 [-1.30, -0.25] | -1.26 [-2.84, +0.32] | -0.45 [-0.83, -0.07] |
| Mixed | -0.43 [-0.87, -0.00] | -0.46 [-0.95, +0.03] | -1.99 [-3.50, -0.48] | -0.28 [-0.64, +0.09] |
| Direct | -0.76 [-1.14, -0.38] | -1.01 [-1.52, -0.51] | -0.18 [-1.48, +1.13] | -0.56 [-0.88, -0.24] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
