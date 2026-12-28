# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.67 | 75.86 | +2.81 | 29.69% | 70.82% | 31.17 |
| V3-A | B | 78.34 | 76.16 | +2.18 | 29.01% | 70.59% | 30.98 |
| Plain 60M | A | 75.35 | 78.04 | -2.69 | 20.45% | 68.02% | 28.74 |
| Plain 60M | B | 75.23 | 78.03 | -2.80 | 20.05% | 67.94% | 29.16 |
| Averaged 60M | A | 75.10 | 78.90 | -3.80 | 19.84% | 67.82% | 28.86 |
| Averaged 60M | B | 74.95 | 79.02 | -4.07 | 18.80% | 67.77% | 28.74 |
| V4.8 | A | 74.47 | 74.45 | +0.02 | 25.54% | 67.19% | 28.50 |
| V4.8 | B | 74.42 | 74.54 | -0.13 | 24.25% | 67.19% | 28.41 |
| Mixed | A | 75.24 | 69.78 | +5.46 | 28.25% | 67.91% | 28.84 |
| Mixed | B | 75.26 | 69.88 | +5.38 | 28.25% | 67.93% | 28.83 |
| Direct | A | 74.93 | 75.40 | -0.47 | 23.50% | 67.53% | 28.31 |
| Direct | B | 74.34 | 75.60 | -1.26 | 21.55% | 67.09% | 27.98 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.33 [-0.60, +1.27] | +0.63 [-0.43, +1.69] | +0.68 [-2.38, +3.74] | +0.23 [-0.56, +1.02] |
| Plain 60M | +0.12 [-0.82, +1.06] | +0.12 [-0.97, +1.21] | +0.40 [-2.58, +3.38] | +0.08 [-0.71, +0.87] |
| Averaged 60M | +0.14 [-0.78, +1.07] | +0.27 [-0.76, +1.30] | +1.04 [-1.80, +3.88] | +0.05 [-0.72, +0.83] |
| V4.8 | +0.05 [-0.95, +1.04] | +0.15 [-0.97, +1.26] | +1.28 [-1.96, +4.53] | -0.00 [-0.84, +0.84] |
| Mixed | -0.02 [-0.96, +0.92] | +0.09 [-0.95, +1.12] | +0.00 [-3.08, +3.08] | -0.02 [-0.82, +0.78] |
| Direct | +0.59 [-0.21, +1.40] | +0.79 [-0.29, +1.86] | +1.94 [-0.81, +4.70] | +0.43 [-0.25, +1.11] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-strategy-confirm/combined/55/model_20000000.onnx` · B `checkpoints/v4-scorer-compact/d2w96/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-strategy-confirm/combined/56/model_20000000.onnx` · B `checkpoints/v4-scorer-compact/d2w96/56/model_20000000.onnx`
