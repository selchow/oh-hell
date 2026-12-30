# Paired match results

1920 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.71 | 76.47 | +3.24 | 29.82% | 71.60% | 32.24 |
| V3-A | B | 79.85 | 76.50 | +3.35 | 30.69% | 71.71% | 32.30 |
| Plain 60M | A | 76.48 | 78.01 | -1.52 | 21.69% | 68.89% | 29.83 |
| Plain 60M | B | 76.59 | 78.07 | -1.48 | 22.70% | 68.97% | 29.71 |
| Averaged 60M | A | 75.96 | 79.12 | -3.15 | 19.62% | 68.47% | 29.42 |
| Averaged 60M | B | 76.48 | 79.16 | -2.68 | 20.29% | 68.88% | 29.79 |
| V4.8 | A | 75.35 | 74.60 | +0.75 | 25.38% | 67.88% | 29.02 |
| V4.8 | B | 75.77 | 74.46 | +1.31 | 27.04% | 68.20% | 29.19 |
| Mixed | A | 76.20 | 69.61 | +6.59 | 31.18% | 68.60% | 29.31 |
| Mixed | B | 76.52 | 69.66 | +6.86 | 32.14% | 68.84% | 29.56 |
| Direct | A | 75.80 | 76.06 | -0.27 | 24.27% | 68.31% | 29.18 |
| Direct | B | 75.78 | 76.07 | -0.29 | 24.47% | 68.28% | 29.08 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.14 [-0.42, +0.13] | -0.11 [-0.43, +0.21] | -0.86 [-1.90, +0.17] | -0.11 [-0.34, +0.12] |
| Plain 60M | -0.10 [-0.39, +0.18] | -0.04 [-0.38, +0.29] | -1.01 [-1.98, -0.04] | -0.08 [-0.32, +0.16] |
| Averaged 60M | -0.51 [-0.80, -0.23] | -0.48 [-0.80, -0.15] | -0.66 [-1.59, +0.27] | -0.41 [-0.65, -0.17] |
| V4.8 | -0.41 [-0.71, -0.12] | -0.55 [-0.89, -0.22] | -1.66 [-2.68, -0.64] | -0.33 [-0.57, -0.08] |
| Mixed | -0.32 [-0.61, -0.04] | -0.28 [-0.60, +0.05] | -0.96 [-1.99, +0.08] | -0.24 [-0.48, -0.01] |
| Direct | +0.02 [-0.22, +0.26] | +0.03 [-0.29, +0.34] | -0.20 [-1.08, +0.67] | +0.03 [-0.17, +0.23] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-entropy-confirm/taper-71/model_20000000.onnx` · B `checkpoints/v4-entropy-confirm/hold-71/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-entropy-confirm/taper-72/model_20000000.onnx` · B `checkpoints/v4-entropy-confirm/hold-72/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-entropy-confirm/taper-73/model_20000000.onnx` · B `checkpoints/v4-entropy-confirm/hold-73/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-entropy-confirm/taper-74/model_20000000.onnx` · B `checkpoints/v4-entropy-confirm/hold-74/model_20000000.onnx`
