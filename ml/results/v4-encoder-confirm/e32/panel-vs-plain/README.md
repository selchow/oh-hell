# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 79.66 | 76.04 | +3.62 | 30.09% | 71.45% | 31.86 |
| V3-A | B | 79.26 | 76.78 | +2.48 | 27.45% | 70.90% | 31.82 |
| Plain 60M | A | 77.81 | 78.26 | -0.44 | 24.46% | 69.99% | 29.68 |
| Plain 60M | B | 76.79 | 78.66 | -1.86 | 21.68% | 68.94% | 29.18 |
| Averaged 60M | A | 77.33 | 79.53 | -2.19 | 22.23% | 69.58% | 29.86 |
| Averaged 60M | B | 76.46 | 79.89 | -3.43 | 17.68% | 68.64% | 29.28 |
| V4.8 | A | 75.59 | 74.18 | +1.40 | 27.32% | 67.95% | 29.14 |
| V4.8 | B | 74.45 | 75.13 | -0.68 | 22.95% | 66.81% | 28.18 |
| Mixed | A | 76.57 | 69.85 | +6.71 | 31.25% | 68.78% | 29.70 |
| Mixed | B | 75.44 | 70.75 | +4.69 | 28.25% | 67.61% | 28.96 |
| Direct | A | 76.70 | 76.11 | +0.59 | 26.35% | 68.99% | 29.37 |
| Direct | B | 74.92 | 76.71 | -1.79 | 21.68% | 67.28% | 28.19 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.40 [-0.47, +1.26] | +1.14 [+0.17, +2.10] | +2.64 [-0.12, +5.40] | +0.55 [-0.16, +1.26] |
| Plain 60M | +1.02 [+0.15, +1.89] | +1.42 [+0.43, +2.41] | +2.78 [+0.23, +5.32] | +1.05 [+0.33, +1.77] |
| Averaged 60M | +0.88 [+0.01, +1.74] | +1.24 [+0.23, +2.24] | +4.55 [+2.13, +6.97] | +0.94 [+0.23, +1.66] |
| V4.8 | +1.13 [+0.26, +2.01] | +2.08 [+1.12, +3.05] | +4.37 [+1.77, +6.97] | +1.14 [+0.42, +1.86] |
| Mixed | +1.13 [+0.28, +1.99] | +2.03 [+1.07, +2.98] | +3.00 [+0.57, +5.44] | +1.17 [+0.46, +1.88] |
| Direct | +1.78 [+1.13, +2.44] | +2.38 [+1.50, +3.26] | +4.67 [+2.62, +6.73] | +1.71 [+1.15, +2.27] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-screen/e32/55/model_20000000.onnx` · B `checkpoints/multicore/workers4-55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-screen/e32/56/model_20000000.onnx` · B `checkpoints/multicore/workers4-56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-encoder-confirm/e32/57/model_20000000.onnx` · B `checkpoints/multicore/workers4-57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-encoder-confirm/e32/58/model_20000000.onnx` · B `checkpoints/multicore/workers4-58/model_20000000.onnx`
