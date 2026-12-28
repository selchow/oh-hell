# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.09 | 76.90 | +2.18 | 27.59% | 70.93% | 31.68 |
| V3-A | B | 79.43 | 77.12 | +2.31 | 29.79% | 71.32% | 32.08 |
| Plain 60M | A | 76.11 | 78.60 | -2.48 | 20.89% | 68.46% | 29.34 |
| Plain 60M | B | 75.79 | 78.20 | -2.41 | 21.41% | 68.34% | 29.12 |
| Averaged 60M | A | 75.01 | 79.52 | -4.51 | 17.10% | 67.50% | 28.97 |
| Averaged 60M | B | 75.01 | 79.78 | -4.76 | 18.66% | 67.61% | 29.06 |
| V4.8 | A | 74.24 | 74.99 | -0.75 | 25.47% | 66.76% | 28.59 |
| V4.8 | B | 74.27 | 74.62 | -0.35 | 25.23% | 66.93% | 29.04 |
| Mixed | A | 75.97 | 69.40 | +6.58 | 33.84% | 68.34% | 29.49 |
| Mixed | B | 75.67 | 69.69 | +5.98 | 29.46% | 68.19% | 29.20 |
| Direct | A | 74.61 | 75.99 | -1.38 | 22.81% | 67.12% | 28.82 |
| Direct | B | 75.02 | 75.85 | -0.83 | 24.28% | 67.58% | 28.87 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.34 [-1.28, +0.60] | -0.13 [-1.18, +0.93] | -2.20 [-5.23, +0.82] | -0.40 [-1.18, +0.39] |
| Plain 60M | +0.33 [-0.61, +1.26] | -0.07 [-1.13, +0.99] | -0.52 [-3.38, +2.34] | +0.11 [-0.67, +0.90] |
| Averaged 60M | -0.01 [-0.93, +0.91] | +0.25 [-0.78, +1.28] | -1.56 [-4.20, +1.07] | -0.11 [-0.88, +0.66] |
| V4.8 | -0.03 [-1.03, +0.96] | -0.41 [-1.54, +0.73] | +0.24 [-2.71, +3.20] | -0.17 [-1.00, +0.66] |
| Mixed | +0.30 [-0.66, +1.27] | +0.60 [-0.49, +1.68] | +4.38 [+1.29, +7.46] | +0.16 [-0.64, +0.96] |
| Direct | -0.41 [-1.15, +0.33] | -0.55 [-1.54, +0.44] | -1.47 [-3.97, +1.04] | -0.46 [-1.09, +0.17] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx` · B `checkpoints/v4-scorer-depth/d1/56/model_20000000.onnx`
