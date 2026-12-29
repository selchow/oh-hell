# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.30 | 75.91 | +3.39 | 30.95% | 71.15% | 32.42 |
| V3-A | B | 78.75 | 76.03 | +2.72 | 30.66% | 70.77% | 32.00 |
| Plain 60M | A | 76.00 | 78.15 | -2.15 | 22.53% | 68.43% | 29.95 |
| Plain 60M | B | 75.23 | 78.03 | -2.80 | 20.33% | 67.83% | 29.30 |
| Averaged 60M | A | 76.22 | 78.99 | -2.77 | 20.43% | 68.62% | 29.87 |
| Averaged 60M | B | 74.68 | 79.14 | -4.46 | 17.73% | 67.40% | 28.47 |
| V4.8 | A | 75.85 | 74.08 | +1.77 | 27.52% | 68.31% | 29.25 |
| V4.8 | B | 74.72 | 74.17 | +0.55 | 26.20% | 67.45% | 28.20 |
| Mixed | A | 76.45 | 69.27 | +7.19 | 32.24% | 68.66% | 30.22 |
| Mixed | B | 75.46 | 69.29 | +6.18 | 29.88% | 67.91% | 29.26 |
| Direct | A | 77.06 | 75.43 | +1.63 | 26.85% | 69.39% | 29.95 |
| Direct | B | 75.34 | 76.00 | -0.66 | 23.29% | 67.99% | 28.68 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.55 [-0.09, +1.19] | +0.66 [-0.05, +1.38] | +0.29 [-1.90, +2.47] | +0.38 [-0.16, +0.91] |
| Plain 60M | +0.77 [+0.13, +1.42] | +0.66 [-0.09, +1.40] | +2.20 [+0.22, +4.17] | +0.60 [+0.05, +1.14] |
| Averaged 60M | +1.54 [+0.89, +2.19] | +1.69 [+0.95, +2.43] | +2.70 [+0.73, +4.67] | +1.22 [+0.68, +1.77] |
| V4.8 | +1.12 [+0.45, +1.80] | +1.22 [+0.47, +1.97] | +1.32 [-0.86, +3.50] | +0.85 [+0.29, +1.42] |
| Mixed | +0.99 [+0.33, +1.65] | +1.01 [+0.28, +1.74] | +2.36 [+0.09, +4.63] | +0.74 [+0.19, +1.30] |
| Direct | +1.72 [+1.22, +2.22] | +2.30 [+1.63, +2.96] | +3.55 [+1.62, +5.49] | +1.40 [+0.98, +1.82] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e16/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e16/58/model_20000000.onnx`
