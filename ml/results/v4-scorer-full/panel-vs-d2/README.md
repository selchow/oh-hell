# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.71 | 77.20 | +2.51 | 28.70% | 71.52% | 32.25 |
| V3-A | B | 77.67 | 77.25 | +0.42 | 26.94% | 69.89% | 30.76 |
| Plain 60M | A | 76.20 | 78.17 | -1.97 | 20.78% | 68.64% | 29.35 |
| Plain 60M | B | 74.60 | 78.45 | -3.85 | 19.50% | 67.38% | 28.35 |
| Averaged 60M | A | 75.70 | 79.83 | -4.13 | 18.85% | 68.14% | 29.40 |
| Averaged 60M | B | 74.30 | 79.67 | -5.37 | 17.90% | 67.05% | 28.69 |
| V4.8 | A | 74.64 | 75.05 | -0.41 | 27.24% | 67.18% | 29.10 |
| V4.8 | B | 73.44 | 74.66 | -1.22 | 25.66% | 66.26% | 28.20 |
| Mixed | A | 75.86 | 70.05 | +5.82 | 31.91% | 68.30% | 29.68 |
| Mixed | B | 74.51 | 69.69 | +4.82 | 27.93% | 67.22% | 28.87 |
| Direct | A | 75.03 | 75.86 | -0.82 | 24.14% | 67.54% | 29.16 |
| Direct | B | 73.81 | 76.26 | -2.45 | 21.91% | 66.62% | 28.03 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +2.03 [+1.10, +2.96] | +2.09 [+0.99, +3.18] | +1.75 [-1.38, +4.89] | +1.64 [+0.85, +2.42] |
| Plain 60M | +1.60 [+0.60, +2.60] | +1.88 [+0.77, +2.98] | +1.28 [-1.37, +3.94] | +1.26 [+0.42, +2.10] |
| Averaged 60M | +1.40 [+0.39, +2.41] | +1.24 [+0.09, +2.39] | +0.95 [-1.82, +3.73] | +1.08 [+0.24, +1.92] |
| V4.8 | +1.20 [+0.15, +2.26] | +0.82 [-0.41, +2.04] | +1.58 [-1.71, +4.87] | +0.92 [+0.02, +1.81] |
| Mixed | +1.35 [+0.36, +2.35] | +1.00 [-0.08, +2.08] | +3.98 [+0.78, +7.18] | +1.08 [+0.24, +1.92] |
| Direct | +1.22 [+0.38, +2.06] | +1.63 [+0.51, +2.75] | +2.23 [-0.44, +4.90] | +0.92 [+0.20, +1.63] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-scorer-full/d2w256/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-scorer-full/d2w256/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d2/56/model_20000000.onnx`
