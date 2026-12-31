# Paired match results

960 deals per lineup, 4 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.16 | 76.24 | +3.92 | 31.02% | 71.99% | 32.29 |
| V3-A | B | 77.29 | 76.07 | +1.22 | 26.15% | 69.93% | 30.02 |
| Plain 60M | A | 77.16 | 77.80 | -0.64 | 22.99% | 69.54% | 29.71 |
| Plain 60M | B | 74.07 | 77.38 | -3.31 | 19.28% | 67.23% | 27.65 |
| Averaged 60M | A | 76.55 | 78.94 | -2.38 | 20.97% | 68.99% | 29.38 |
| Averaged 60M | B | 73.73 | 78.60 | -4.88 | 16.72% | 66.92% | 27.46 |
| V4.8 | A | 75.97 | 74.73 | +1.24 | 26.35% | 68.45% | 29.16 |
| V4.8 | B | 73.43 | 74.48 | -1.05 | 22.19% | 66.63% | 27.35 |
| Mixed | A | 76.68 | 70.00 | +6.69 | 31.29% | 69.05% | 29.38 |
| Mixed | B | 74.38 | 69.41 | +4.97 | 27.60% | 67.43% | 27.92 |
| Direct | A | 75.78 | 75.10 | +0.68 | 25.95% | 68.26% | 28.89 |
| Direct | B | 72.98 | 76.04 | -3.06 | 19.31% | 66.23% | 27.00 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +2.87 [+2.39, +3.35] | +2.70 [+2.16, +3.24] | +4.87 [+3.28, +6.46] | +2.07 [+1.66, +2.47] |
| Plain 60M | +3.09 [+2.60, +3.58] | +2.67 [+2.10, +3.23] | +3.71 [+2.20, +5.22] | +2.31 [+1.89, +2.72] |
| Averaged 60M | +2.83 [+2.34, +3.31] | +2.49 [+1.96, +3.03] | +4.24 [+2.80, +5.69] | +2.07 [+1.67, +2.47] |
| V4.8 | +2.54 [+2.04, +3.04] | +2.29 [+1.72, +2.86] | +4.16 [+2.60, +5.71] | +1.82 [+1.40, +2.23] |
| Mixed | +2.31 [+1.82, +2.79] | +1.72 [+1.17, +2.27] | +3.69 [+2.07, +5.32] | +1.62 [+1.21, +2.02] |
| Direct | +2.80 [+2.40, +3.20] | +3.73 [+3.20, +4.27] | +6.63 [+5.24, +8.03] | +2.03 [+1.69, +2.37] |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/55/model_20000000.onnx` · B `checkpoints/v4-epochs/epochs4/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/56/model_20000000.onnx` · B `checkpoints/v4-epochs/epochs4/56/model_20000000.onnx`
- [Pair 2](2.json) · [Records](2.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/57/model_20000000.onnx` · B `checkpoints/v4-epochs/epochs4/57/model_20000000.onnx`
- [Pair 3](3.json) · [Records](3.jsonl) · A `checkpoints/v4-batch-interaction/e4b256/58/model_20000000.onnx` · B `checkpoints/v4-epochs/epochs4/58/model_20000000.onnx`
