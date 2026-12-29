# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.45 | 76.29 | +5.16 | 33.92% | 72.92% | 33.07 |
| V3-A | B | 82.18 | 75.97 | +6.21 | 37.09% | 73.59% | 33.63 |
| Plain 60M | A | 77.39 | 77.75 | -0.37 | 22.67% | 69.55% | 29.88 |
| Plain 60M | B | 77.82 | 77.60 | +0.22 | 24.12% | 69.98% | 30.33 |
| Averaged 60M | A | 77.59 | 79.33 | -1.74 | 21.51% | 69.69% | 30.24 |
| Averaged 60M | B | 78.01 | 79.19 | -1.18 | 22.80% | 70.10% | 30.38 |
| V4.8 | A | 75.79 | 74.30 | +1.49 | 27.98% | 68.05% | 28.95 |
| V4.8 | B | 76.21 | 74.04 | +2.16 | 30.03% | 68.52% | 29.08 |
| Mixed | A | 76.96 | 70.28 | +6.68 | 31.74% | 69.06% | 29.74 |
| Mixed | B | 77.85 | 70.06 | +7.78 | 33.58% | 69.91% | 30.20 |
| Direct | A | 76.12 | 76.42 | -0.30 | 24.25% | 68.43% | 28.93 |
| Direct | B | 77.14 | 76.08 | +1.06 | 25.74% | 69.35% | 29.44 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.73 [-1.36, -0.11] | -1.05 [-1.77, -0.33] | -3.17 [-5.63, -0.71] | -0.68 [-1.21, -0.15] |
| Plain 60M | -0.43 [-1.07, +0.21] | -0.58 [-1.32, +0.16] | -1.45 [-3.64, +0.74] | -0.43 [-0.97, +0.11] |
| Averaged 60M | -0.42 [-1.09, +0.25] | -0.57 [-1.33, +0.20] | -1.29 [-3.37, +0.78] | -0.42 [-0.98, +0.15] |
| V4.8 | -0.42 [-1.10, +0.26] | -0.67 [-1.47, +0.12] | -2.06 [-4.41, +0.29] | -0.46 [-1.04, +0.11] |
| Mixed | -0.89 [-1.58, -0.19] | -1.10 [-1.87, -0.33] | -1.84 [-4.12, +0.44] | -0.85 [-1.43, -0.27] |
| Direct | -1.02 [-1.56, -0.48] | -1.36 [-2.08, -0.64] | -1.48 [-3.35, +0.38] | -0.92 [-1.38, -0.47] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-lr-tail/hold/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-lr-tail/hold/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-lr-tail/hold/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-lr-tail/hold/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
