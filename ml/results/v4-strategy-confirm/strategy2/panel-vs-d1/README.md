# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.06 | 76.33 | +2.73 | 28.52% | 71.14% | 31.42 |
| V3-A | B | 77.91 | 76.15 | +1.76 | 28.33% | 70.23% | 30.54 |
| Plain 60M | A | 75.35 | 78.26 | -2.91 | 20.66% | 67.99% | 29.02 |
| Plain 60M | B | 75.39 | 78.09 | -2.70 | 20.56% | 68.06% | 28.98 |
| Averaged 60M | A | 74.89 | 79.15 | -4.26 | 18.68% | 67.64% | 28.45 |
| Averaged 60M | B | 75.01 | 78.83 | -3.82 | 17.03% | 67.79% | 28.53 |
| V4.8 | A | 73.89 | 73.71 | +0.18 | 25.94% | 66.76% | 27.83 |
| V4.8 | B | 74.33 | 73.76 | +0.57 | 23.56% | 67.14% | 28.12 |
| Mixed | A | 75.96 | 70.22 | +5.74 | 29.41% | 68.51% | 29.35 |
| Mixed | B | 75.58 | 70.17 | +5.40 | 28.49% | 68.17% | 29.09 |
| Direct | A | 74.65 | 75.68 | -1.03 | 24.38% | 67.29% | 28.37 |
| Direct | B | 74.37 | 75.78 | -1.41 | 21.94% | 67.07% | 27.97 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +1.15 [+0.16, +2.13] | +0.97 [-0.19, +2.12] | +0.19 [-2.97, +3.36] | +0.91 [+0.08, +1.74] |
| Plain 60M | -0.04 [-1.02, +0.95] | -0.21 [-1.31, +0.89] | +0.10 [-2.50, +2.71] | -0.07 [-0.90, +0.76] |
| Averaged 60M | -0.12 [-1.09, +0.86] | -0.44 [-1.55, +0.67] | +1.65 [-1.21, +4.51] | -0.16 [-0.97, +0.66] |
| V4.8 | -0.45 [-1.42, +0.53] | -0.39 [-1.49, +0.71] | +2.38 [-0.63, +5.38] | -0.37 [-1.20, +0.45] |
| Mixed | +0.38 [-0.57, +1.33] | +0.34 [-0.74, +1.41] | +0.92 [-2.39, +4.23] | +0.34 [-0.45, +1.14] |
| Direct | +0.28 [-0.53, +1.09] | +0.38 [-0.70, +1.46] | +2.45 [-0.25, +5.15] | +0.22 [-0.47, +0.91] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-strategy-confirm/strategy2/57/model_20000000.onnx` · B `checkpoints/v4-narrow-confirm/w96/57/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-strategy-confirm/strategy2/58/model_20000000.onnx` · B `checkpoints/v4-narrow-confirm/w96/58/model_20000000.onnx`
