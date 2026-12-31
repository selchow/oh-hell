# Paired match results

960 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.46 | 76.18 | +4.28 | 31.58% | 72.12% | 32.54 |
| V3-A | B | 80.42 | 76.12 | +4.30 | 31.83% | 72.12% | 32.58 |
| Plain 60M | A | 77.67 | 77.90 | -0.22 | 24.03% | 69.86% | 30.29 |
| Plain 60M | B | 77.43 | 77.74 | -0.31 | 23.34% | 69.71% | 30.15 |
| Averaged 60M | A | 77.32 | 79.15 | -1.83 | 21.65% | 69.53% | 30.01 |
| Averaged 60M | B | 77.60 | 78.87 | -1.27 | 22.60% | 69.80% | 30.50 |
| V4.8 | A | 76.51 | 74.76 | +1.75 | 28.56% | 68.79% | 29.56 |
| V4.8 | B | 76.60 | 74.59 | +2.02 | 27.61% | 68.90% | 29.85 |
| Mixed | A | 77.08 | 70.27 | +6.80 | 31.78% | 69.22% | 29.79 |
| Mixed | B | 77.12 | 69.98 | +7.14 | 33.28% | 69.32% | 29.97 |
| Direct | A | 76.42 | 76.52 | -0.10 | 23.69% | 68.70% | 29.45 |
| Direct | B | 76.64 | 76.44 | +0.20 | 25.09% | 68.93% | 29.71 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.03 [-0.42, +0.48] | -0.02 [-0.54, +0.49] | -0.24 [-1.85, +1.36] | -0.01 [-0.39, +0.37] |
| Plain 60M | +0.24 [-0.23, +0.72] | +0.08 [-0.46, +0.62] | +0.69 [-0.85, +2.23] | +0.15 [-0.25, +0.55] |
| Averaged 60M | -0.28 [-0.72, +0.16] | -0.56 [-1.05, -0.07] | -0.94 [-2.33, +0.45] | -0.27 [-0.64, +0.10] |
| V4.8 | -0.09 [-0.55, +0.38] | -0.26 [-0.81, +0.28] | +0.95 [-0.67, +2.58] | -0.11 [-0.50, +0.29] |
| Mixed | -0.04 [-0.50, +0.42] | -0.34 [-0.84, +0.16] | -1.50 [-3.05, +0.04] | -0.10 [-0.49, +0.29] |
| Direct | -0.23 [-0.61, +0.15] | -0.30 [-0.81, +0.20] | -1.40 [-2.69, -0.11] | -0.23 [-0.56, +0.09] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-minibatch/batch256/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-minibatch/batch256/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-minibatch/batch256/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-minibatch/batch256/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
