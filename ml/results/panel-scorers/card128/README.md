# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 76.13 | 76.16 | -0.03 | 25.68% | 68.61% | 29.40 |
| V3-A | B | 78.02 | 76.22 | +1.80 | 29.51% | 70.12% | 30.35 |
| Plain 60M | A | 75.10 | 78.07 | -2.97 | 22.55% | 67.81% | 28.87 |
| Plain 60M | B | 76.63 | 78.19 | -1.56 | 23.04% | 69.02% | 30.13 |
| Averaged 60M | A | 74.24 | 78.76 | -4.51 | 18.75% | 67.12% | 28.12 |
| Averaged 60M | B | 75.45 | 79.15 | -3.70 | 18.54% | 68.08% | 28.91 |
| V4.8 | A | 73.99 | 74.10 | -0.11 | 25.10% | 66.80% | 27.98 |
| V4.8 | B | 74.74 | 74.41 | +0.33 | 26.98% | 67.38% | 28.24 |
| Mixed | A | 74.87 | 70.09 | +4.78 | 29.53% | 67.49% | 28.62 |
| Mixed | B | 75.64 | 69.85 | +5.79 | 30.83% | 68.09% | 28.89 |
| Direct | A | 74.02 | 75.75 | -1.73 | 21.68% | 66.92% | 27.92 |
| Direct | B | 74.67 | 75.53 | -0.86 | 24.29% | 67.43% | 28.01 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.89 [-2.88, -0.90] | -1.84 [-3.01, -0.66] | -3.83 [-7.16, -0.49] | -1.51 [-2.33, -0.69] |
| Plain 60M | -1.53 [-2.55, -0.51] | -1.41 [-2.55, -0.28] | -0.49 [-3.26, +2.28] | -1.21 [-2.06, -0.35] |
| Averaged 60M | -1.21 [-2.22, -0.19] | -0.81 [-1.96, +0.34] | +0.21 [-2.58, +3.00] | -0.96 [-1.80, -0.11] |
| V4.8 | -0.75 [-1.82, +0.32] | -0.44 [-1.66, +0.77] | -1.88 [-5.15, +1.40] | -0.57 [-1.46, +0.31] |
| Mixed | -0.76 [-1.81, +0.28] | -1.01 [-2.18, +0.16] | -1.30 [-4.37, +1.77] | -0.60 [-1.48, +0.27] |
| Direct | -0.65 [-1.48, +0.18] | -0.86 [-1.97, +0.24] | -2.61 [-5.24, +0.02] | -0.51 [-1.21, +0.19] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer/card128/55/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer/card128/56/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/56/model_20000000.onnx`
