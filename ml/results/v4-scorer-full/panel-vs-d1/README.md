# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.71 | 77.20 | +2.51 | 28.70% | 71.52% | 32.25 |
| V3-A | B | 79.43 | 77.12 | +2.31 | 29.79% | 71.32% | 32.08 |
| Plain 60M | A | 76.20 | 78.17 | -1.97 | 20.78% | 68.64% | 29.35 |
| Plain 60M | B | 75.79 | 78.20 | -2.41 | 21.41% | 68.34% | 29.12 |
| Averaged 60M | A | 75.70 | 79.83 | -4.13 | 18.85% | 68.14% | 29.40 |
| Averaged 60M | B | 75.01 | 79.78 | -4.76 | 18.66% | 67.61% | 29.06 |
| V4.8 | A | 74.64 | 75.05 | -0.41 | 27.24% | 67.18% | 29.10 |
| V4.8 | B | 74.27 | 74.62 | -0.35 | 25.23% | 66.93% | 29.04 |
| Mixed | A | 75.86 | 70.05 | +5.82 | 31.91% | 68.30% | 29.68 |
| Mixed | B | 75.67 | 69.69 | +5.98 | 29.46% | 68.19% | 29.20 |
| Direct | A | 74.64 | 75.83 | -1.19 | 23.14% | 67.21% | 28.65 |
| Direct | B | 74.93 | 75.74 | -0.80 | 23.61% | 67.52% | 28.89 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.28 [-0.67, +1.24] | +0.20 [-0.90, +1.30] | -1.09 [-4.44, +2.25] | +0.20 [-0.61, +1.00] |
| Plain 60M | +0.41 [-0.60, +1.42] | +0.44 [-0.72, +1.61] | -0.62 [-3.64, +2.39] | +0.29 [-0.56, +1.14] |
| Averaged 60M | +0.68 [-0.30, +1.66] | +0.63 [-0.47, +1.73] | +0.19 [-2.50, +2.88] | +0.52 [-0.30, +1.34] |
| V4.8 | +0.37 [-0.62, +1.36] | -0.06 [-1.23, +1.11] | +2.01 [-1.18, +5.20] | +0.25 [-0.59, +1.09] |
| Mixed | +0.19 [-0.77, +1.16] | -0.16 [-1.24, +0.91] | +2.45 [-0.77, +5.67] | +0.11 [-0.69, +0.92] |
| Direct | -0.29 [-1.12, +0.54] | -0.39 [-1.50, +0.72] | -0.47 [-3.34, +2.41] | -0.31 [-1.02, +0.40] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-full/d2w256/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-full/d2w256/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
