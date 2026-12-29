# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.40 | 75.90 | +3.50 | 30.02% | 71.19% | 32.58 |
| V3-A | B | 79.19 | 76.09 | +3.10 | 28.67% | 71.07% | 32.40 |
| Plain 60M | A | 76.01 | 78.16 | -2.15 | 21.33% | 68.39% | 30.13 |
| Plain 60M | B | 75.61 | 78.14 | -2.52 | 22.37% | 68.11% | 29.68 |
| Averaged 60M | A | 75.81 | 78.87 | -3.05 | 20.90% | 68.22% | 29.72 |
| Averaged 60M | B | 75.09 | 79.34 | -4.25 | 19.73% | 67.68% | 29.01 |
| V4.8 | A | 75.55 | 74.21 | +1.34 | 27.95% | 68.04% | 28.98 |
| V4.8 | B | 75.38 | 74.22 | +1.17 | 26.81% | 67.94% | 28.72 |
| Mixed | A | 75.82 | 69.16 | +6.67 | 30.83% | 68.09% | 29.72 |
| Mixed | B | 75.81 | 69.33 | +6.48 | 31.25% | 68.12% | 29.83 |
| Direct | A | 76.25 | 75.70 | +0.55 | 25.09% | 68.67% | 29.43 |
| Direct | B | 75.74 | 75.87 | -0.13 | 24.33% | 68.27% | 29.07 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.21 [-0.41, +0.82] | +0.39 [-0.33, +1.11] | +1.35 [-0.83, +3.53] | +0.12 [-0.40, +0.63] |
| Plain 60M | +0.40 [-0.27, +1.07] | +0.37 [-0.39, +1.14] | -1.04 [-3.01, +0.93] | +0.28 [-0.29, +0.84] |
| Averaged 60M | +0.72 [+0.07, +1.38] | +1.20 [+0.46, +1.93] | +1.17 [-0.73, +3.08] | +0.54 [-0.01, +1.09] |
| V4.8 | +0.17 [-0.47, +0.80] | +0.17 [-0.55, +0.89] | +1.15 [-0.94, +3.23] | +0.10 [-0.42, +0.63] |
| Mixed | +0.02 [-0.64, +0.67] | +0.18 [-0.57, +0.93] | -0.42 [-2.59, +1.75] | -0.03 [-0.57, +0.52] |
| Direct | +0.51 [-0.02, +1.04] | +0.68 [-0.03, +1.38] | +0.76 [-1.10, +2.62] | +0.40 [-0.05, +0.84] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e8/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e8/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-final/e8/57/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-final/e8/58/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e32/58/model_20000000.onnx`
