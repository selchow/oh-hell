# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.09 | 76.10 | +2.00 | 29.39% | 70.21% | 30.29 |
| V3-A | B | 78.02 | 76.22 | +1.80 | 29.51% | 70.12% | 30.35 |
| Plain 60M | A | 76.76 | 78.18 | -1.42 | 23.18% | 69.10% | 29.75 |
| Plain 60M | B | 76.63 | 78.19 | -1.56 | 23.04% | 69.02% | 30.13 |
| Averaged 60M | A | 75.45 | 78.96 | -3.51 | 19.79% | 68.08% | 28.45 |
| Averaged 60M | B | 75.45 | 79.15 | -3.70 | 18.54% | 68.08% | 28.91 |
| V4.8 | A | 75.11 | 74.25 | +0.86 | 26.09% | 67.69% | 28.21 |
| V4.8 | B | 74.74 | 74.41 | +0.33 | 26.98% | 67.38% | 28.24 |
| Mixed | A | 75.77 | 69.96 | +5.81 | 31.08% | 68.17% | 28.78 |
| Mixed | B | 75.64 | 69.85 | +5.79 | 30.83% | 68.09% | 28.89 |
| Direct | A | 74.88 | 76.08 | -1.20 | 22.24% | 67.57% | 28.08 |
| Direct | B | 75.59 | 75.85 | -0.26 | 26.12% | 68.20% | 28.55 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.07 [-0.80, +0.95] | +0.20 [-0.85, +1.24] | -0.11 [-3.20, +2.98] | +0.08 [-0.65, +0.81] |
| Plain 60M | +0.13 [-0.83, +1.09] | +0.14 [-0.96, +1.23] | +0.14 [-2.62, +2.90] | +0.08 [-0.72, +0.89] |
| Averaged 60M | +0.00 [-0.98, +0.98] | +0.19 [-0.92, +1.31] | +1.25 [-1.66, +4.16] | +0.00 [-0.82, +0.82] |
| V4.8 | +0.37 [-0.62, +1.36] | +0.53 [-0.59, +1.65] | -0.89 [-4.03, +2.26] | +0.31 [-0.52, +1.15] |
| Mixed | +0.13 [-0.81, +1.07] | +0.02 [-1.07, +1.10] | +0.24 [-2.98, +3.47] | +0.07 [-0.72, +0.87] |
| Direct | -0.70 [-1.46, +0.05] | -0.94 [-1.94, +0.07] | -3.88 [-6.45, -1.31] | -0.64 [-1.27, +0.00] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer/card384/55/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer/card384/56/model_20000000.onnx` · B `checkpoints/v4-narrow-restart/w96/56/model_20000000.onnx`
