# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.97 | 76.67 | +4.30 | 29.83% | 72.55% | 33.41 |
| V3-A | B | 81.67 | 76.83 | +4.84 | 30.80% | 73.14% | 33.45 |
| Plain 60M | A | 79.32 | 78.28 | +1.04 | 26.04% | 71.24% | 31.60 |
| Plain 60M | B | 78.74 | 78.57 | +0.17 | 23.68% | 70.70% | 31.09 |
| Averaged 60M | A | 79.33 | 79.10 | +0.23 | 23.12% | 71.20% | 31.70 |
| Averaged 60M | B | 78.85 | 79.19 | -0.34 | 23.12% | 70.80% | 31.07 |
| V4.8 | A | 78.50 | 73.96 | +4.54 | 33.18% | 70.51% | 30.69 |
| V4.8 | B | 78.44 | 74.44 | +4.00 | 31.61% | 70.43% | 30.59 |
| Mixed | A | 78.16 | 69.96 | +8.20 | 34.27% | 70.10% | 31.14 |
| Mixed | B | 78.08 | 70.08 | +8.00 | 32.55% | 70.06% | 30.82 |
| Direct | A | 77.96 | 76.12 | +1.84 | 27.46% | 70.07% | 30.34 |
| Direct | B | 76.65 | 76.56 | +0.09 | 25.17% | 68.95% | 29.20 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.70 [-1.49, +0.09] | -0.54 [-1.42, +0.35] | -0.97 [-3.75, +1.80] | -0.58 [-1.24, +0.08] |
| Plain 60M | +0.58 [-0.29, +1.44] | +0.87 [-0.10, +1.83] | +2.36 [-0.65, +5.38] | +0.54 [-0.17, +1.26] |
| Averaged 60M | +0.48 [-0.37, +1.34] | +0.57 [-0.38, +1.53] | +0.00 [-2.71, +2.71] | +0.40 [-0.32, +1.11] |
| V4.8 | +0.07 [-0.85, +0.98] | +0.55 [-0.50, +1.60] | +1.56 [-1.57, +4.70] | +0.08 [-0.68, +0.84] |
| Mixed | +0.08 [-0.88, +1.04] | +0.20 [-0.86, +1.26] | +1.72 [-1.59, +5.03] | +0.04 [-0.76, +0.85] |
| Direct | +1.31 [+0.58, +2.05] | +1.75 [+0.77, +2.73] | +2.28 [-0.52, +5.09] | +1.13 [+0.50, +1.75] |

## Bid coverage by model

Counts pool all lineups including both direct seats. Dashes mark illegal bids. Pair files include exact makes and counts by lineup. A zero is an observation, not proof a bid is impossible.
**Unobserved bids in long hands**

- Pair 0 A never bid 5 in 3360 decisions with 8 cards.
- Pair 0 A never bid 5 in 3360 decisions with 9 cards.
- Pair 0 A never bid 5 in 3360 decisions with 10 cards.
- Pair 0 B never bid 4, 5 in 3360 decisions with 8 cards.
- Pair 0 B never bid 4, 5 in 3360 decisions with 9 cards.
- Pair 0 B never bid 4, 5 in 3360 decisions with 10 cards.
- Pair 1 A never bid 4, 5 in 3360 decisions with 8 cards.
- Pair 1 A never bid 4, 5 in 3360 decisions with 9 cards.
- Pair 1 A never bid 4, 5 in 3360 decisions with 10 cards.
- Pair 1 B never bid 4, 5 in 3360 decisions with 8 cards.
- Pair 1 B never bid 4, 5 in 3360 decisions with 9 cards.
- Pair 1 B never bid 4, 5 in 3360 decisions with 10 cards.


| Pair | Side | Cards | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | A | 1 | 2558 | 802 | – | – | – | – | – | – | – | – | – |
| 0 | A | 2 | 2153 | 1107 | 100 | – | – | – | – | – | – | – | – |
| 0 | A | 3 | 1689 | 1317 | 332 | 22 | – | – | – | – | – | – | – |
| 0 | A | 4 | 1104 | 1539 | 606 | 105 | 6 | – | – | – | – | – | – |
| 0 | A | 5 | 760 | 1576 | 774 | 221 | 29 | 0 | – | – | – | – | – |
| 0 | A | 6 | 569 | 1411 | 948 | 355 | 77 | 0 | 0 | – | – | – | – |
| 0 | A | 7 | 331 | 1132 | 1219 | 514 | 164 | 0 | 0 | 0 | – | – | – |
| 0 | A | 8 | 262 | 972 | 1166 | 719 | 241 | 0 | 0 | 0 | 0 | – | – |
| 0 | A | 9 | 171 | 781 | 1131 | 923 | 354 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | A | 10 | 101 | 635 | 1083 | 925 | 616 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | B | 1 | 2562 | 798 | – | – | – | – | – | – | – | – | – |
| 0 | B | 2 | 2112 | 1141 | 107 | – | – | – | – | – | – | – | – |
| 0 | B | 3 | 1653 | 1384 | 300 | 23 | – | – | – | – | – | – | – |
| 0 | B | 4 | 1042 | 1605 | 600 | 113 | 0 | – | – | – | – | – | – |
| 0 | B | 5 | 699 | 1667 | 735 | 259 | 0 | 0 | – | – | – | – | – |
| 0 | B | 6 | 502 | 1483 | 967 | 408 | 0 | 0 | 0 | – | – | – | – |
| 0 | B | 7 | 306 | 1132 | 1259 | 663 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | B | 8 | 225 | 991 | 1238 | 906 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | B | 9 | 145 | 733 | 1208 | 1274 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | B | 10 | 58 | 624 | 1082 | 1596 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | A | 1 | 2544 | 816 | – | – | – | – | – | – | – | – | – |
| 1 | A | 2 | 2118 | 1142 | 100 | – | – | – | – | – | – | – | – |
| 1 | A | 3 | 1635 | 1370 | 329 | 26 | – | – | – | – | – | – | – |
| 1 | A | 4 | 1067 | 1574 | 609 | 110 | 0 | – | – | – | – | – | – |
| 1 | A | 5 | 777 | 1568 | 785 | 230 | 0 | 0 | – | – | – | – | – |
| 1 | A | 6 | 603 | 1432 | 927 | 398 | 0 | 0 | 0 | – | – | – | – |
| 1 | A | 7 | 378 | 1125 | 1203 | 654 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | A | 8 | 255 | 1020 | 1238 | 847 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | A | 9 | 184 | 784 | 1175 | 1217 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | A | 10 | 100 | 644 | 1069 | 1547 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | B | 1 | 2550 | 810 | – | – | – | – | – | – | – | – | – |
| 1 | B | 2 | 2099 | 1152 | 109 | – | – | – | – | – | – | – | – |
| 1 | B | 3 | 1556 | 1465 | 311 | 28 | – | – | – | – | – | – | – |
| 1 | B | 4 | 977 | 1681 | 590 | 112 | 0 | – | – | – | – | – | – |
| 1 | B | 5 | 638 | 1746 | 732 | 244 | 0 | 0 | – | – | – | – | – |
| 1 | B | 6 | 449 | 1618 | 897 | 396 | 0 | 0 | 0 | – | – | – | – |
| 1 | B | 7 | 241 | 1275 | 1200 | 644 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | B | 8 | 123 | 1152 | 1229 | 856 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | B | 9 | 86 | 810 | 1228 | 1236 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | B | 10 | 45 | 630 | 1163 | 1522 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-bid-early/bid08/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-bid-early/bid08/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
