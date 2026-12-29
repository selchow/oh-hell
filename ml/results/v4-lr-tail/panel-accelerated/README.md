# Paired match results

480 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.99 | 75.80 | +6.19 | 36.68% | 73.43% | 33.43 |
| V3-A | B | 82.18 | 75.97 | +6.21 | 37.09% | 73.59% | 33.63 |
| Plain 60M | A | 77.92 | 77.56 | +0.36 | 23.15% | 70.08% | 30.23 |
| Plain 60M | B | 77.82 | 77.60 | +0.22 | 24.12% | 69.98% | 30.33 |
| Averaged 60M | A | 78.34 | 79.06 | -0.72 | 22.81% | 70.43% | 30.56 |
| Averaged 60M | B | 78.01 | 79.19 | -1.18 | 22.80% | 70.10% | 30.38 |
| V4.8 | A | 75.54 | 74.12 | +1.42 | 28.66% | 67.96% | 28.56 |
| V4.8 | B | 76.21 | 74.04 | +2.16 | 30.03% | 68.52% | 29.08 |
| Mixed | A | 77.63 | 69.96 | +7.68 | 33.79% | 69.72% | 30.23 |
| Mixed | B | 77.85 | 70.06 | +7.78 | 33.58% | 69.91% | 30.20 |
| Direct | A | 76.71 | 76.12 | +0.59 | 25.50% | 69.00% | 29.25 |
| Direct | B | 76.91 | 76.05 | +0.86 | 25.40% | 69.14% | 29.35 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.19 [-0.71, +0.32] | -0.02 [-0.61, +0.57] | -0.41 [-2.47, +1.66] | -0.16 [-0.59, +0.27] |
| Plain 60M | +0.10 [-0.43, +0.64] | +0.15 [-0.46, +0.75] | -0.98 [-2.95, +1.00] | +0.10 [-0.35, +0.55] |
| Averaged 60M | +0.32 [-0.25, +0.89] | +0.45 [-0.21, +1.11] | +0.01 [-1.83, +1.84] | +0.32 [-0.16, +0.80] |
| V4.8 | -0.67 [-1.28, -0.06] | -0.74 [-1.44, -0.05] | -1.37 [-3.43, +0.68] | -0.55 [-1.06, -0.04] |
| Mixed | -0.21 [-0.82, +0.39] | -0.11 [-0.79, +0.58] | +0.22 [-1.81, +2.25] | -0.19 [-0.70, +0.31] |
| Direct | -0.20 [-0.67, +0.27] | -0.27 [-0.90, +0.36] | +0.10 [-1.63, +1.83] | -0.14 [-0.54, +0.26] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-lr-tail/accelerated/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-lr-tail/accelerated/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-lr-tail/accelerated/57/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-lr-tail/accelerated/58/model_20000000.onnx` · B `checkpoints/v4-encoder-final/e12/58/model_20000000.onnx`
