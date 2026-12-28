# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.57 | 76.88 | +1.69 | 30.05% | 70.64% | 31.22 |
| V3-A | B | 77.67 | 77.25 | +0.42 | 26.94% | 69.89% | 30.76 |
| Plain 60M | A | 75.78 | 78.26 | -2.47 | 19.76% | 68.34% | 29.22 |
| Plain 60M | B | 74.60 | 78.45 | -3.85 | 19.50% | 67.38% | 28.35 |
| Averaged 60M | A | 74.22 | 79.82 | -5.61 | 16.51% | 66.94% | 28.48 |
| Averaged 60M | B | 74.30 | 79.67 | -5.37 | 17.90% | 67.05% | 28.69 |
| V4.8 | A | 73.99 | 75.01 | -1.02 | 22.97% | 66.70% | 28.43 |
| V4.8 | B | 73.44 | 74.66 | -1.22 | 25.66% | 66.26% | 28.20 |
| Mixed | A | 75.10 | 69.81 | +5.29 | 31.56% | 67.70% | 29.07 |
| Mixed | B | 74.51 | 69.69 | +4.82 | 27.93% | 67.22% | 28.87 |
| Direct | A | 74.35 | 75.93 | -1.58 | 22.56% | 67.02% | 28.60 |
| Direct | B | 73.74 | 76.14 | -2.40 | 22.21% | 66.57% | 28.04 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.89 [-0.10, +1.88] | +1.27 [+0.11, +2.43] | +3.11 [+0.05, +6.17] | +0.75 [-0.08, +1.58] |
| Plain 60M | +1.18 [+0.20, +2.17] | +1.37 [+0.26, +2.49] | +0.26 [-2.58, +3.10] | +0.97 [+0.14, +1.80] |
| Averaged 60M | -0.08 [-1.07, +0.90] | -0.23 [-1.31, +0.85] | -1.39 [-4.18, +1.40] | -0.11 [-0.93, +0.71] |
| V4.8 | +0.55 [-0.47, +1.57] | +0.21 [-0.96, +1.37] | -2.69 [-5.66, +0.28] | +0.44 [-0.42, +1.30] |
| Mixed | +0.59 [-0.44, +1.63] | +0.48 [-0.67, +1.62] | +3.63 [+0.49, +6.76] | +0.48 [-0.39, +1.35] |
| Direct | +0.62 [-0.22, +1.46] | +0.82 [-0.30, +1.94] | +0.35 [-2.23, +2.92] | +0.45 [-0.26, +1.16] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-compact/d2w96/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-compact/d2w96/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d2/56/model_20000000.onnx`
