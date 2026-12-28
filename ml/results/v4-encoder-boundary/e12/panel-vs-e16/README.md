# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.92 | 76.22 | +4.71 | 33.94% | 72.49% | 32.19 |
| V3-A | B | 80.68 | 76.19 | +4.49 | 33.92% | 72.38% | 32.16 |
| Plain 60M | A | 78.45 | 77.56 | +0.89 | 26.20% | 70.47% | 30.69 |
| Plain 60M | B | 78.06 | 77.69 | +0.37 | 25.71% | 70.26% | 30.24 |
| Averaged 60M | A | 78.38 | 78.42 | -0.04 | 23.80% | 70.41% | 30.34 |
| Averaged 60M | B | 78.16 | 78.58 | -0.42 | 22.66% | 70.28% | 30.43 |
| V4.8 | A | 77.16 | 73.87 | +3.29 | 29.77% | 69.27% | 29.75 |
| V4.8 | B | 76.62 | 73.63 | +2.99 | 31.13% | 68.94% | 29.38 |
| Mixed | A | 77.92 | 69.60 | +8.32 | 33.18% | 69.93% | 30.03 |
| Mixed | B | 77.17 | 69.62 | +7.55 | 32.55% | 69.43% | 29.56 |
| Direct | A | 77.01 | 76.26 | +0.75 | 26.71% | 69.15% | 29.67 |
| Direct | B | 76.78 | 76.34 | +0.44 | 25.85% | 69.08% | 29.63 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.25 [-0.57, +1.07] | +0.22 [-0.77, +1.21] | +0.02 [-2.96, +2.99] | +0.11 [-0.57, +0.80] |
| Plain 60M | +0.38 [-0.51, +1.27] | +0.52 [-0.50, +1.54] | +0.49 [-2.61, +3.59] | +0.21 [-0.54, +0.96] |
| Averaged 60M | +0.22 [-0.65, +1.08] | +0.38 [-0.62, +1.38] | +1.15 [-1.54, +3.84] | +0.13 [-0.60, +0.85] |
| V4.8 | +0.54 [-0.42, +1.50] | +0.30 [-0.77, +1.37] | -1.35 [-4.38, +1.68] | +0.33 [-0.47, +1.14] |
| Mixed | +0.75 [-0.14, +1.65] | +0.77 [-0.26, +1.80] | +0.62 [-2.45, +3.70] | +0.50 [-0.25, +1.25] |
| Direct | +0.23 [-0.49, +0.95] | +0.30 [-0.66, +1.26] | +0.86 [-1.72, +3.44] | +0.07 [-0.54, +0.68] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx` · B `checkpoints/v4-encoder-confirm/e16/56/model_20000000.onnx`
