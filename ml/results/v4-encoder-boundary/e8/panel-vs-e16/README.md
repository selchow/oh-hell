# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.17 | 76.11 | +4.06 | 33.77% | 71.78% | 32.08 |
| V3-A | B | 80.68 | 76.19 | +4.49 | 33.92% | 72.38% | 32.16 |
| Plain 60M | A | 77.63 | 77.80 | -0.17 | 25.05% | 69.74% | 29.91 |
| Plain 60M | B | 78.06 | 77.69 | +0.37 | 25.71% | 70.26% | 30.24 |
| Averaged 60M | A | 78.39 | 78.50 | -0.11 | 23.78% | 70.40% | 30.43 |
| Averaged 60M | B | 78.16 | 78.58 | -0.42 | 22.66% | 70.28% | 30.43 |
| V4.8 | A | 76.50 | 73.80 | +2.70 | 30.35% | 68.71% | 29.21 |
| V4.8 | B | 76.62 | 73.63 | +2.99 | 31.13% | 68.94% | 29.38 |
| Mixed | A | 77.85 | 69.77 | +8.09 | 32.83% | 69.78% | 30.16 |
| Mixed | B | 77.17 | 69.62 | +7.55 | 32.55% | 69.43% | 29.56 |
| Direct | A | 76.64 | 76.03 | +0.61 | 25.92% | 68.82% | 29.55 |
| Direct | B | 76.52 | 76.07 | +0.46 | 26.81% | 68.85% | 29.53 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.51 [-1.36, +0.33] | -0.43 [-1.40, +0.53] | -0.16 [-3.17, +2.86] | -0.59 [-1.30, +0.11] |
| Plain 60M | -0.44 [-1.31, +0.43] | -0.55 [-1.55, +0.46] | -0.66 [-3.60, +2.28] | -0.52 [-1.25, +0.21] |
| Averaged 60M | +0.23 [-0.62, +1.08] | +0.31 [-0.65, +1.27] | +1.13 [-1.53, +3.79] | +0.11 [-0.60, +0.83] |
| V4.8 | -0.12 [-1.04, +0.80] | -0.28 [-1.32, +0.75] | -0.78 [-3.79, +2.23] | -0.23 [-1.00, +0.54] |
| Mixed | +0.68 [-0.22, +1.58] | +0.54 [-0.46, +1.53] | +0.28 [-2.82, +3.37] | +0.35 [-0.39, +1.10] |
| Direct | +0.12 [-0.65, +0.89] | +0.16 [-0.87, +1.18] | -0.89 [-3.53, +1.76] | -0.03 [-0.68, +0.62] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e8/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e8/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx`
