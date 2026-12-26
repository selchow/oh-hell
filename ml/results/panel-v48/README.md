# V4.8 (A) versus original 384×3 (B)

Both trained for 20M steps on seeds 55 and 56. [Lineups and interpretation](../../EVALUATION.md#modern-opponent-panel) · [Tactical review](../panel-bank-v1/README.md)

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 78.02 | 76.22 | +1.80 | 29.51% | 70.12% | 30.35 |
| V3-A | B | 78.54 | 77.05 | +1.49 | 28.12% | 70.34% | 30.67 |
| Plain 60M | A | 76.63 | 78.19 | -1.56 | 23.04% | 69.02% | 30.13 |
| Plain 60M | B | 76.05 | 78.63 | -2.58 | 21.04% | 68.30% | 29.30 |
| Averaged 60M | A | 75.45 | 79.15 | -3.70 | 18.54% | 68.08% | 28.91 |
| Averaged 60M | B | 76.14 | 79.55 | -3.41 | 20.16% | 68.42% | 29.36 |
| V4.8 | A | 74.74 | 74.41 | +0.33 | 26.98% | 67.38% | 28.24 |
| V4.8 | B | 75.49 | 74.94 | +0.55 | 26.15% | 67.72% | 28.83 |
| Mixed | A | 75.64 | 69.85 | +5.79 | 30.83% | 68.09% | 28.89 |
| Mixed | B | 76.05 | 70.87 | +5.18 | 31.18% | 68.12% | 29.07 |
| Direct | A | 75.90 | 76.31 | -0.41 | 24.61% | 68.44% | 29.04 |
| Direct | B | 75.12 | 76.57 | -1.45 | 22.76% | 67.53% | 28.21 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.52 [-1.54, +0.50] | +0.31 [-0.88, +1.50] | +1.38 [-1.95, +4.71] | -0.22 [-1.07, +0.64] |
| Plain 60M | +0.58 [-0.52, +1.68] | +1.02 [-0.21, +2.26] | +2.00 [-1.14, +5.14] | +0.72 [-0.20, +1.64] |
| Averaged 60M | -0.69 [-1.80, +0.41] | -0.29 [-1.52, +0.94] | -1.61 [-4.57, +1.34] | -0.33 [-1.25, +0.58] |
| V4.8 | -0.75 [-1.92, +0.42] | -0.22 [-1.52, +1.09] | +0.83 [-2.61, +4.28] | -0.34 [-1.33, +0.64] |
| Mixed | -0.41 [-1.53, +0.70] | +0.61 [-0.66, +1.88] | -0.35 [-3.79, +3.10] | -0.03 [-0.96, +0.90] |
| Direct | +0.77 [-0.10, +1.65] | +1.03 [-0.13, +2.20] | +1.85 [-0.89, +4.59] | +0.92 [+0.17, +1.66] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-narrow-restart/w96/55/model_20000000.onnx` · B `checkpoints/multicore/workers4-55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-narrow-restart/w96/56/model_20000000.onnx` · B `checkpoints/multicore/workers4-56/model_20000000.onnx`
