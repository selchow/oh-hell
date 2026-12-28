# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.67 | 75.86 | +2.81 | 29.69% | 70.82% | 31.17 |
| V3-A | B | 79.57 | 76.06 | +3.51 | 29.58% | 71.47% | 31.73 |
| Plain 60M | A | 75.35 | 78.04 | -2.69 | 20.45% | 68.02% | 28.74 |
| Plain 60M | B | 75.88 | 77.86 | -1.98 | 23.18% | 68.34% | 29.39 |
| Averaged 60M | A | 75.10 | 78.90 | -3.80 | 19.84% | 67.82% | 28.86 |
| Averaged 60M | B | 76.04 | 78.93 | -2.90 | 18.49% | 68.54% | 29.05 |
| V4.8 | A | 74.47 | 74.45 | +0.02 | 25.54% | 67.19% | 28.50 |
| V4.8 | B | 74.79 | 74.56 | +0.23 | 25.42% | 67.38% | 28.78 |
| Mixed | A | 75.24 | 69.78 | +5.46 | 28.25% | 67.91% | 28.84 |
| Mixed | B | 76.57 | 69.76 | +6.81 | 31.51% | 68.91% | 29.77 |
| Direct | A | 73.99 | 75.54 | -1.55 | 22.49% | 66.72% | 27.79 |
| Direct | B | 75.07 | 75.18 | -0.10 | 24.60% | 67.57% | 28.63 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.90 [-1.86, +0.07] | -0.70 [-1.83, +0.42] | +0.10 [-3.04, +3.24] | -0.65 [-1.46, +0.17] |
| Plain 60M | -0.53 [-1.49, +0.44] | -0.71 [-1.79, +0.38] | -2.73 [-5.73, +0.28] | -0.32 [-1.13, +0.49] |
| Averaged 60M | -0.94 [-1.84, -0.03] | -0.90 [-1.90, +0.09] | +1.35 [-1.48, +4.19] | -0.72 [-1.48, +0.04] |
| V4.8 | -0.32 [-1.29, +0.65] | -0.21 [-1.32, +0.91] | +0.12 [-3.15, +3.39] | -0.19 [-0.99, +0.62] |
| Mixed | -1.33 [-2.26, -0.40] | -1.35 [-2.38, -0.31] | -3.26 [-6.29, -0.24] | -1.00 [-1.78, -0.22] |
| Direct | -1.08 [-1.86, -0.31] | -1.45 [-2.48, -0.42] | -2.11 [-4.65, +0.43] | -0.85 [-1.51, -0.19] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-strategy-confirm/combined/55/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-strategy-confirm/combined/56/model_20000000.onnx` · B `checkpoints/v4-strategy-depth/strategy2/56/model_20000000.onnx`
