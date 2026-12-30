# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.85 | 75.89 | +4.96 | 33.12% | 72.29% | 33.12 |
| V3-A | B | 80.62 | 76.01 | +4.62 | 32.53% | 72.20% | 33.08 |
| Plain 60M | A | 77.58 | 78.02 | -0.44 | 25.08% | 69.56% | 30.57 |
| Plain 60M | B | 77.51 | 77.84 | -0.33 | 23.85% | 69.61% | 30.44 |
| Averaged 60M | A | 77.29 | 79.16 | -1.87 | 22.26% | 69.26% | 30.52 |
| Averaged 60M | B | 77.04 | 79.07 | -2.03 | 21.95% | 69.19% | 30.20 |
| V4.8 | A | 77.37 | 75.02 | +2.35 | 30.00% | 69.32% | 30.36 |
| V4.8 | B | 76.66 | 75.01 | +1.65 | 28.44% | 68.80% | 29.55 |
| Mixed | A | 77.32 | 70.03 | +7.29 | 32.37% | 69.21% | 30.14 |
| Mixed | B | 76.76 | 70.27 | +6.49 | 30.72% | 68.85% | 29.64 |
| Direct | A | 77.28 | 76.82 | +0.46 | 25.77% | 69.33% | 30.27 |
| Direct | B | 77.46 | 76.76 | +0.70 | 26.64% | 69.58% | 30.22 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.23 [-0.33, +0.78] | +0.34 [-0.28, +0.97] | +0.59 [-1.56, +2.74] | +0.08 [-0.38, +0.55] |
| Plain 60M | +0.07 [-0.55, +0.68] | -0.11 [-0.78, +0.56] | +1.23 [-0.77, +3.24] | -0.06 [-0.57, +0.46] |
| Averaged 60M | +0.25 [-0.31, +0.81] | +0.16 [-0.47, +0.79] | +0.30 [-1.71, +2.32] | +0.07 [-0.40, +0.54] |
| V4.8 | +0.71 [+0.12, +1.30] | +0.70 [+0.05, +1.35] | +1.56 [-0.54, +3.66] | +0.52 [+0.03, +1.01] |
| Mixed | +0.56 [-0.01, +1.13] | +0.80 [+0.16, +1.44] | +1.65 [-0.40, +3.69] | +0.36 [-0.12, +0.84] |
| Direct | -0.18 [-0.67, +0.32] | -0.24 [-0.89, +0.42] | -0.88 [-2.80, +1.04] | -0.25 [-0.66, +0.17] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-entropy-taper/taper/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-entropy-taper/taper/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-entropy-taper/taper/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-entropy-taper/taper/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
