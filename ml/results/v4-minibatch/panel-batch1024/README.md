# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.36 | 75.96 | +2.39 | 27.89% | 70.58% | 31.20 |
| V3-A | B | 80.97 | 75.99 | +4.98 | 33.49% | 72.54% | 32.93 |
| Plain 60M | A | 75.14 | 77.87 | -2.73 | 20.71% | 67.90% | 28.85 |
| Plain 60M | B | 76.87 | 78.08 | -1.21 | 22.19% | 69.18% | 29.95 |
| Averaged 60M | A | 75.05 | 78.60 | -3.55 | 17.23% | 67.83% | 29.11 |
| Averaged 60M | B | 77.02 | 79.01 | -1.99 | 20.44% | 69.31% | 30.30 |
| V4.8 | A | 74.37 | 74.13 | +0.23 | 25.10% | 67.19% | 28.26 |
| V4.8 | B | 76.88 | 74.15 | +2.73 | 30.17% | 69.08% | 30.19 |
| Mixed | A | 75.19 | 69.94 | +5.25 | 29.84% | 67.89% | 28.55 |
| Mixed | B | 76.93 | 70.11 | +6.82 | 32.97% | 69.11% | 29.94 |
| Direct | A | 73.82 | 75.92 | -2.10 | 21.49% | 66.83% | 27.64 |
| Direct | B | 76.10 | 75.16 | +0.95 | 25.76% | 68.51% | 29.37 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -2.62 [-3.33, -1.90] | -2.59 [-3.38, -1.79] | -5.60 [-7.96, -3.24] | -1.96 [-2.56, -1.37] |
| Plain 60M | -1.73 [-2.41, -1.05] | -1.52 [-2.29, -0.75] | -1.48 [-3.65, +0.70] | -1.29 [-1.85, -0.72] |
| Averaged 60M | -1.97 [-2.70, -1.24] | -1.56 [-2.36, -0.76] | -3.21 [-5.30, -1.12] | -1.48 [-2.08, -0.88] |
| V4.8 | -2.51 [-3.22, -1.81] | -2.50 [-3.30, -1.69] | -5.08 [-7.25, -2.91] | -1.89 [-2.47, -1.30] |
| Mixed | -1.74 [-2.44, -1.03] | -1.56 [-2.36, -0.76] | -3.12 [-5.48, -0.77] | -1.22 [-1.81, -0.64] |
| Direct | -2.28 [-2.83, -1.73] | -3.04 [-3.78, -2.31] | -4.26 [-6.15, -2.38] | -1.68 [-2.15, -1.22] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-minibatch/batch1024/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-minibatch/batch1024/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-minibatch/batch1024/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-minibatch/batch1024/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
