# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.47 | 76.84 | +1.63 | 28.91% | 70.46% | 31.36 |
| V3-A | B | 79.43 | 77.12 | +2.31 | 29.79% | 71.32% | 32.08 |
| Plain 60M | A | 74.87 | 78.26 | -3.39 | 21.09% | 67.47% | 28.67 |
| Plain 60M | B | 75.79 | 78.20 | -2.41 | 21.41% | 68.34% | 29.12 |
| Averaged 60M | A | 73.93 | 79.53 | -5.60 | 17.01% | 66.64% | 28.24 |
| Averaged 60M | B | 75.01 | 79.78 | -4.76 | 18.66% | 67.61% | 29.06 |
| V4.8 | A | 73.34 | 74.85 | -1.51 | 23.94% | 66.05% | 28.17 |
| V4.8 | B | 74.27 | 74.62 | -0.35 | 25.23% | 66.93% | 29.04 |
| Mixed | A | 74.08 | 70.00 | +4.08 | 26.88% | 66.83% | 28.11 |
| Mixed | B | 75.67 | 69.69 | +5.98 | 29.46% | 68.19% | 29.20 |
| Direct | A | 73.28 | 75.96 | -2.68 | 20.07% | 66.08% | 27.78 |
| Direct | B | 74.68 | 75.50 | -0.82 | 24.78% | 67.31% | 28.58 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.96 [-1.97, +0.05] | -0.68 [-1.80, +0.45] | -0.89 [-3.97, +2.20] | -0.86 [-1.71, -0.02] |
| Plain 60M | -0.92 [-1.98, +0.15] | -0.98 [-2.20, +0.25] | -0.31 [-3.38, +2.76] | -0.87 [-1.77, +0.02] |
| Averaged 60M | -1.08 [-2.06, -0.10] | -0.84 [-1.92, +0.25] | -1.65 [-4.24, +0.94] | -0.98 [-1.80, -0.16] |
| V4.8 | -0.93 [-1.91, +0.05] | -1.16 [-2.31, -0.01] | -1.28 [-4.26, +1.69] | -0.88 [-1.69, -0.06] |
| Mixed | -1.59 [-2.60, -0.58] | -1.90 [-3.01, -0.79] | -2.59 [-5.81, +0.63] | -1.35 [-2.20, -0.51] |
| Direct | -1.40 [-2.19, -0.60] | -1.86 [-2.92, -0.80] | -4.70 [-7.15, -2.26] | -1.22 [-1.90, -0.55] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-depth/d3/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-depth/d3/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
