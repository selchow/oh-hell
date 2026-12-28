# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.35 | 76.34 | +2.01 | 30.63% | 70.43% | 30.51 |
| V3-A | B | 78.02 | 76.22 | +1.80 | 29.51% | 70.12% | 30.35 |
| Plain 60M | A | 76.44 | 78.47 | -2.02 | 23.23% | 68.85% | 29.83 |
| Plain 60M | B | 76.63 | 78.19 | -1.56 | 23.04% | 69.02% | 30.13 |
| Averaged 60M | A | 75.64 | 79.39 | -3.76 | 21.35% | 68.25% | 28.73 |
| Averaged 60M | B | 75.45 | 79.15 | -3.70 | 18.54% | 68.08% | 28.91 |
| V4.8 | A | 74.90 | 74.31 | +0.59 | 26.09% | 67.44% | 28.65 |
| V4.8 | B | 74.74 | 74.41 | +0.33 | 26.98% | 67.38% | 28.24 |
| Mixed | A | 76.41 | 69.95 | +6.47 | 30.52% | 68.73% | 29.40 |
| Mixed | B | 75.64 | 69.85 | +5.79 | 30.83% | 68.09% | 28.89 |
| Direct | A | 74.87 | 75.96 | -1.09 | 22.41% | 67.55% | 28.40 |
| Direct | B | 75.26 | 75.83 | -0.57 | 25.16% | 67.89% | 28.36 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.32 [-0.60, +1.25] | +0.21 [-0.88, +1.29] | +1.12 [-2.23, +4.47] | +0.30 [-0.47, +1.07] |
| Plain 60M | -0.19 [-1.14, +0.77] | -0.47 [-1.54, +0.60] | +0.19 [-2.76, +3.14] | -0.17 [-0.97, +0.64] |
| Averaged 60M | +0.19 [-0.80, +1.18] | -0.05 [-1.19, +1.08] | +2.81 [-0.14, +5.76] | +0.17 [-0.67, +1.00] |
| V4.8 | +0.16 [-0.87, +1.18] | +0.26 [-0.89, +1.40] | -0.89 [-4.00, +2.23] | +0.06 [-0.79, +0.92] |
| Mixed | +0.78 [-0.17, +1.72] | +0.67 [-0.33, +1.68] | -0.31 [-3.45, +2.82] | +0.64 [-0.15, +1.42] |
| Direct | -0.39 [-1.12, +0.35] | -0.51 [-1.50, +0.47] | -2.75 [-5.20, -0.30] | -0.34 [-0.97, +0.28] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer/card512/55/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer/card512/56/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/56/model_20000000.onnx`
