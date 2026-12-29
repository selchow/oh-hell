# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.30 | 75.91 | +3.39 | 30.95% | 71.15% | 32.42 |
| V3-A | B | 79.19 | 76.09 | +3.10 | 28.67% | 71.07% | 32.40 |
| Plain 60M | A | 76.00 | 78.15 | -2.15 | 22.53% | 68.43% | 29.95 |
| Plain 60M | B | 75.61 | 78.14 | -2.52 | 22.37% | 68.11% | 29.68 |
| Averaged 60M | A | 76.22 | 78.99 | -2.77 | 20.43% | 68.62% | 29.87 |
| Averaged 60M | B | 75.09 | 79.34 | -4.25 | 19.73% | 67.68% | 29.01 |
| V4.8 | A | 75.85 | 74.08 | +1.77 | 27.52% | 68.31% | 29.25 |
| V4.8 | B | 75.38 | 74.22 | +1.17 | 26.81% | 67.94% | 28.72 |
| Mixed | A | 76.45 | 69.27 | +7.19 | 32.24% | 68.66% | 30.22 |
| Mixed | B | 75.81 | 69.33 | +6.48 | 31.25% | 68.12% | 29.83 |
| Direct | A | 76.62 | 75.82 | +0.80 | 25.31% | 69.01% | 29.71 |
| Direct | B | 75.88 | 76.06 | -0.18 | 24.09% | 68.36% | 29.17 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.11 [-0.49, +0.71] | +0.29 [-0.41, +0.98] | +2.27 [+0.22, +4.33] | +0.07 [-0.43, +0.58] |
| Plain 60M | +0.39 [-0.29, +1.07] | +0.38 [-0.39, +1.14] | +0.16 [-1.89, +2.20] | +0.32 [-0.25, +0.89] |
| Averaged 60M | +1.13 [+0.51, +1.76] | +1.48 [+0.78, +2.19] | +0.70 [-1.32, +2.72] | +0.94 [+0.42, +1.47] |
| V4.8 | +0.46 [-0.18, +1.10] | +0.61 [-0.14, +1.35] | +0.71 [-1.49, +2.91] | +0.37 [-0.17, +0.91] |
| Mixed | +0.65 [-0.01, +1.30] | +0.71 [-0.02, +1.44] | +0.99 [-1.25, +3.23] | +0.54 [-0.01, +1.09] |
| Direct | +0.74 [+0.24, +1.24] | +0.99 [+0.32, +1.65] | +1.22 [-0.66, +3.10] | +0.64 [+0.22, +1.07] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/58/model_20000000.onnx`
