# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.91 | 76.08 | +3.84 | 30.66% | 71.67% | 32.04 |
| V3-A | B | 78.65 | 76.01 | +2.63 | 27.76% | 70.64% | 31.33 |
| Plain 60M | A | 77.86 | 78.28 | -0.43 | 23.44% | 70.05% | 29.70 |
| Plain 60M | B | 76.29 | 78.37 | -2.08 | 21.88% | 68.79% | 28.53 |
| Averaged 60M | A | 77.22 | 79.30 | -2.08 | 21.60% | 69.49% | 29.71 |
| Averaged 60M | B | 76.13 | 79.34 | -3.21 | 18.52% | 68.64% | 28.96 |
| V4.8 | A | 75.25 | 74.01 | +1.23 | 27.17% | 67.61% | 29.08 |
| V4.8 | B | 73.49 | 74.11 | -0.63 | 23.57% | 66.25% | 27.58 |
| Mixed | A | 76.59 | 69.82 | +6.77 | 33.23% | 68.84% | 29.15 |
| Mixed | B | 75.37 | 70.16 | +5.21 | 30.45% | 67.86% | 28.80 |
| Direct | A | 75.68 | 75.46 | +0.21 | 25.69% | 68.06% | 29.11 |
| Direct | B | 74.72 | 75.78 | -1.07 | 23.48% | 67.36% | 28.21 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +1.27 [+0.35, +2.18] | +1.20 [+0.15, +2.25] | +2.90 [+0.04, +5.76] | +1.03 [+0.27, +1.79] |
| Plain 60M | +1.57 [+0.60, +2.54] | +1.65 [+0.57, +2.74] | +1.56 [-1.47, +4.60] | +1.26 [+0.45, +2.07] |
| Averaged 60M | +1.09 [+0.21, +1.98] | +1.13 [+0.11, +2.16] | +3.07 [+0.27, +5.87] | +0.85 [+0.12, +1.59] |
| V4.8 | +1.76 [+0.75, +2.77] | +1.86 [+0.71, +3.01] | +3.60 [+0.30, +6.91] | +1.36 [+0.52, +2.21] |
| Mixed | +1.22 [+0.30, +2.14] | +1.56 [+0.55, +2.57] | +2.78 [-0.33, +5.89] | +0.98 [+0.21, +1.75] |
| Direct | +0.96 [+0.20, +1.73] | +1.28 [+0.26, +2.30] | +2.21 [-0.29, +4.72] | +0.70 [+0.05, +1.35] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-confirm/e32/57/model_20000000.onnx` · B `checkpoints/v4-strategy-confirm/strategy2/57/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-confirm/e32/58/model_20000000.onnx` · B `checkpoints/v4-strategy-confirm/strategy2/58/model_20000000.onnx`
