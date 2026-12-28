# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 77.67 | 77.25 | +0.42 | 26.94% | 69.89% | 30.76 |
| V3-A | B | 79.43 | 77.12 | +2.31 | 29.79% | 71.32% | 32.08 |
| Plain 60M | A | 74.60 | 78.45 | -3.85 | 19.50% | 67.38% | 28.35 |
| Plain 60M | B | 75.79 | 78.20 | -2.41 | 21.41% | 68.34% | 29.12 |
| Averaged 60M | A | 74.30 | 79.67 | -5.37 | 17.90% | 67.05% | 28.69 |
| Averaged 60M | B | 75.01 | 79.78 | -4.76 | 18.66% | 67.61% | 29.06 |
| V4.8 | A | 73.44 | 74.66 | -1.22 | 25.66% | 66.26% | 28.20 |
| V4.8 | B | 74.27 | 74.62 | -0.35 | 25.23% | 66.93% | 29.04 |
| Mixed | A | 74.51 | 69.69 | +4.82 | 27.93% | 67.22% | 28.87 |
| Mixed | B | 75.67 | 69.69 | +5.98 | 29.46% | 68.19% | 29.20 |
| Direct | A | 73.87 | 76.09 | -2.22 | 20.83% | 66.66% | 28.25 |
| Direct | B | 74.77 | 75.79 | -1.02 | 23.59% | 67.36% | 28.87 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.75 [-2.68, -0.82] | -1.88 [-2.96, -0.81] | -2.85 [-5.93, +0.24] | -1.44 [-2.21, -0.66] |
| Plain 60M | -1.19 [-2.21, -0.17] | -1.44 [-2.57, -0.30] | -1.91 [-4.80, +0.98] | -0.97 [-1.83, -0.11] |
| Averaged 60M | -0.72 [-1.69, +0.26] | -0.61 [-1.71, +0.49] | -0.76 [-3.54, +2.01] | -0.56 [-1.38, +0.25] |
| V4.8 | -0.83 [-1.84, +0.17] | -0.88 [-2.01, +0.26] | +0.43 [-2.73, +3.60] | -0.67 [-1.51, +0.18] |
| Mixed | -1.16 [-2.16, -0.15] | -1.16 [-2.26, -0.07] | -1.53 [-4.57, +1.52] | -0.97 [-1.81, -0.13] |
| Direct | -0.90 [-1.72, -0.08] | -1.20 [-2.29, -0.11] | -2.76 [-5.36, -0.16] | -0.70 [-1.40, -0.01] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-depth/d2/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-depth/d2/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
