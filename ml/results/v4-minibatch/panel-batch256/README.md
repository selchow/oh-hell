# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.17 | 75.89 | +5.28 | 33.72% | 72.65% | 33.04 |
| V3-A | B | 80.97 | 75.99 | +4.98 | 33.49% | 72.54% | 32.93 |
| Plain 60M | A | 77.39 | 77.85 | -0.46 | 24.78% | 69.54% | 30.54 |
| Plain 60M | B | 76.87 | 78.08 | -1.21 | 22.19% | 69.18% | 29.95 |
| Averaged 60M | A | 77.01 | 78.84 | -1.82 | 22.24% | 69.21% | 30.30 |
| Averaged 60M | B | 77.02 | 79.01 | -1.99 | 20.44% | 69.31% | 30.30 |
| V4.8 | A | 76.40 | 74.41 | +1.99 | 28.33% | 68.63% | 29.70 |
| V4.8 | B | 76.88 | 74.15 | +2.73 | 30.17% | 69.08% | 30.19 |
| Mixed | A | 77.14 | 69.94 | +7.19 | 32.87% | 69.21% | 29.91 |
| Mixed | B | 76.93 | 70.11 | +6.82 | 32.97% | 69.11% | 29.94 |
| Direct | A | 76.36 | 76.18 | +0.18 | 24.78% | 68.65% | 29.48 |
| Direct | B | 76.31 | 76.20 | +0.11 | 24.78% | 68.69% | 29.62 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.20 [-0.44, +0.83] | +0.30 [-0.43, +1.04] | +0.23 [-1.96, +2.43] | +0.11 [-0.43, +0.65] |
| Plain 60M | +0.52 [-0.12, +1.15] | +0.75 [-0.00, +1.51] | +2.60 [+0.45, +4.75] | +0.36 [-0.17, +0.89] |
| Averaged 60M | -0.00 [-0.65, +0.64] | +0.17 [-0.53, +0.88] | +1.80 [-0.15, +3.75] | -0.10 [-0.64, +0.44] |
| V4.8 | -0.48 [-1.13, +0.17] | -0.74 [-1.49, +0.02] | -1.84 [-3.97, +0.29] | -0.45 [-0.99, +0.09] |
| Mixed | +0.21 [-0.44, +0.86] | +0.38 [-0.34, +1.09] | -0.10 [-2.20, +2.01] | +0.10 [-0.45, +0.65] |
| Direct | +0.05 [-0.50, +0.60] | +0.07 [-0.66, +0.80] | +0.00 [-1.88, +1.88] | -0.04 [-0.50, +0.43] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-minibatch/batch256/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-minibatch/batch256/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-minibatch/batch256/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-minibatch/batch256/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
