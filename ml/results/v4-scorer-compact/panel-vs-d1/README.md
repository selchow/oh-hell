# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.57 | 76.88 | +1.69 | 30.05% | 70.64% | 31.22 |
| V3-A | B | 79.43 | 77.12 | +2.31 | 29.79% | 71.32% | 32.08 |
| Plain 60M | A | 75.78 | 78.26 | -2.47 | 19.76% | 68.34% | 29.22 |
| Plain 60M | B | 75.79 | 78.20 | -2.41 | 21.41% | 68.34% | 29.12 |
| Averaged 60M | A | 74.22 | 79.82 | -5.61 | 16.51% | 66.94% | 28.48 |
| Averaged 60M | B | 75.01 | 79.78 | -4.76 | 18.66% | 67.61% | 29.06 |
| V4.8 | A | 73.99 | 75.01 | -1.02 | 22.97% | 66.70% | 28.43 |
| V4.8 | B | 74.27 | 74.62 | -0.35 | 25.23% | 66.93% | 29.04 |
| Mixed | A | 75.10 | 69.81 | +5.29 | 31.56% | 67.70% | 29.07 |
| Mixed | B | 75.67 | 69.69 | +5.98 | 29.46% | 68.19% | 29.20 |
| Direct | A | 73.99 | 75.84 | -1.85 | 22.69% | 66.71% | 28.31 |
| Direct | B | 74.37 | 75.72 | -1.35 | 23.48% | 67.07% | 28.51 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.86 [-1.85, +0.13] | -0.62 [-1.73, +0.50] | +0.26 [-2.87, +3.39] | -0.69 [-1.52, +0.14] |
| Plain 60M | -0.01 [-1.02, +1.00] | -0.06 [-1.17, +1.05] | -1.65 [-4.59, +1.29] | +0.00 [-0.85, +0.85] |
| Averaged 60M | -0.80 [-1.74, +0.14] | -0.84 [-1.91, +0.22] | -2.15 [-4.87, +0.56] | -0.68 [-1.46, +0.11] |
| V4.8 | -0.28 [-1.28, +0.72] | -0.67 [-1.86, +0.52] | -2.26 [-5.35, +0.84] | -0.23 [-1.07, +0.61] |
| Mixed | -0.57 [-1.54, +0.41] | -0.69 [-1.76, +0.38] | +2.10 [-1.05, +5.26] | -0.49 [-1.31, +0.33] |
| Direct | -0.38 [-1.24, +0.49] | -0.50 [-1.66, +0.65] | -0.79 [-3.42, +1.84] | -0.36 [-1.10, +0.38] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-compact/d2w96/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-compact/d2w96/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
