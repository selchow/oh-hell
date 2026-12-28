# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.02 | 76.34 | +3.68 | 30.36% | 71.79% | 32.04 |
| V3-A | B | 79.41 | 76.00 | +3.40 | 29.51% | 71.24% | 31.68 |
| Plain 60M | A | 77.82 | 78.41 | -0.59 | 23.66% | 70.02% | 29.88 |
| Plain 60M | B | 77.76 | 78.23 | -0.46 | 25.49% | 69.93% | 29.67 |
| Averaged 60M | A | 77.25 | 79.15 | -1.90 | 23.37% | 69.55% | 29.64 |
| Averaged 60M | B | 77.44 | 79.76 | -2.31 | 22.86% | 69.67% | 30.02 |
| V4.8 | A | 76.04 | 74.15 | +1.89 | 28.39% | 68.33% | 29.54 |
| V4.8 | B | 75.51 | 73.99 | +1.53 | 27.45% | 67.86% | 29.23 |
| Mixed | A | 77.38 | 69.70 | +7.68 | 31.30% | 69.51% | 30.09 |
| Mixed | B | 76.92 | 69.98 | +6.94 | 31.02% | 69.06% | 30.19 |
| Direct | A | 76.27 | 76.15 | +0.13 | 25.89% | 68.63% | 29.44 |
| Direct | B | 76.26 | 76.15 | +0.11 | 25.31% | 68.60% | 29.20 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.61 [-0.29, +1.52] | +0.28 [-0.82, +1.38] | +0.85 [-2.22, +3.92] | +0.55 [-0.21, +1.31] |
| Plain 60M | +0.05 [-0.85, +0.95] | -0.13 [-1.17, +0.90] | -1.82 [-4.91, +1.26] | +0.09 [-0.66, +0.85] |
| Averaged 60M | -0.20 [-1.13, +0.74] | +0.41 [-0.61, +1.43] | +0.50 [-2.15, +3.16] | -0.11 [-0.90, +0.67] |
| V4.8 | +0.53 [-0.42, +1.48] | +0.36 [-0.72, +1.45] | +0.94 [-2.17, +4.05] | +0.47 [-0.32, +1.26] |
| Mixed | +0.46 [-0.43, +1.36] | +0.74 [-0.30, +1.78] | +0.28 [-2.78, +3.34] | +0.45 [-0.30, +1.20] |
| Direct | +0.01 [-0.71, +0.73] | +0.02 [-0.94, +0.98] | +0.57 [-1.91, +3.06] | +0.03 [-0.58, +0.63] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e24/55/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e24/56/model_20000000.onnx` · B `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx`
