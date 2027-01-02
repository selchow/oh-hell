# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.50 | 76.67 | +3.83 | 29.84% | 72.27% | 33.02 |
| V3-A | B | 81.67 | 76.83 | +4.84 | 30.80% | 73.14% | 33.45 |
| Plain 60M | A | 78.11 | 77.88 | +0.23 | 24.69% | 70.32% | 30.69 |
| Plain 60M | B | 78.74 | 78.57 | +0.17 | 23.68% | 70.70% | 31.09 |
| Averaged 60M | A | 78.16 | 79.15 | -0.99 | 22.27% | 70.31% | 30.87 |
| Averaged 60M | B | 78.85 | 79.19 | -0.34 | 23.12% | 70.80% | 31.07 |
| V4.8 | A | 77.47 | 74.14 | +3.33 | 31.44% | 69.71% | 29.89 |
| V4.8 | B | 78.44 | 74.44 | +4.00 | 31.61% | 70.43% | 30.59 |
| Mixed | A | 77.69 | 70.22 | +7.47 | 32.81% | 69.83% | 30.62 |
| Mixed | B | 78.08 | 70.08 | +8.00 | 32.55% | 70.06% | 30.82 |
| Direct | A | 77.20 | 76.17 | +1.03 | 26.70% | 69.57% | 29.71 |
| Direct | B | 76.88 | 76.27 | +0.61 | 25.78% | 69.13% | 29.42 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.17 [-1.97, -0.37] | -1.01 [-1.90, -0.11] | -0.95 [-3.86, +1.95] | -0.86 [-1.54, -0.19] |
| Plain 60M | -0.63 [-1.54, +0.28] | +0.06 [-0.96, +1.08] | +1.01 [-2.05, +4.07] | -0.38 [-1.14, +0.39] |
| Averaged 60M | -0.69 [-1.58, +0.20] | -0.65 [-1.70, +0.39] | -0.85 [-3.90, +2.20] | -0.49 [-1.24, +0.26] |
| V4.8 | -0.97 [-1.85, -0.09] | -0.67 [-1.64, +0.31] | -0.17 [-3.13, +2.78] | -0.72 [-1.46, +0.02] |
| Mixed | -0.39 [-1.31, +0.52] | -0.53 [-1.52, +0.46] | +0.26 [-2.95, +3.47] | -0.23 [-1.00, +0.54] |
| Direct | +0.32 [-0.40, +1.04] | +0.43 [-0.53, +1.38] | +0.92 [-1.73, +3.57] | +0.44 [-0.17, +1.05] |

## Bid coverage by model

Counts pool all lineups including both direct seats. Dashes mark illegal bids. Pair files include exact makes and counts by lineup. A zero is an observation, not proof a bid is impossible.
**Unobserved bids in long hands**

- Pair 0 A never bid 4, 5 in 3360 decisions with 8 cards.
- Pair 0 A never bid 4, 5 in 3360 decisions with 9 cards.
- Pair 0 A never bid 4, 5 in 3360 decisions with 10 cards.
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
| 0 | A | 1 | 2538 | 822 | – | – | – | – | – | – | – | – | – |
| 0 | A | 2 | 2122 | 1139 | 99 | – | – | – | – | – | – | – | – |
| 0 | A | 3 | 1685 | 1345 | 324 | 6 | – | – | – | – | – | – | – |
| 0 | A | 4 | 1086 | 1581 | 602 | 91 | 0 | – | – | – | – | – | – |
| 0 | A | 5 | 767 | 1605 | 767 | 221 | 0 | 0 | – | – | – | – | – |
| 0 | A | 6 | 540 | 1497 | 957 | 366 | 0 | 0 | 0 | – | – | – | – |
| 0 | A | 7 | 368 | 1102 | 1266 | 624 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | A | 8 | 272 | 1011 | 1254 | 823 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | A | 9 | 184 | 765 | 1293 | 1118 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | A | 10 | 107 | 642 | 1183 | 1428 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | B | 1 | 2562 | 798 | – | – | – | – | – | – | – | – | – |
| 0 | B | 2 | 2111 | 1142 | 107 | – | – | – | – | – | – | – | – |
| 0 | B | 3 | 1653 | 1384 | 300 | 23 | – | – | – | – | – | – | – |
| 0 | B | 4 | 1043 | 1605 | 600 | 112 | 0 | – | – | – | – | – | – |
| 0 | B | 5 | 700 | 1666 | 737 | 257 | 0 | 0 | – | – | – | – | – |
| 0 | B | 6 | 500 | 1485 | 967 | 408 | 0 | 0 | 0 | – | – | – | – |
| 0 | B | 7 | 305 | 1129 | 1264 | 662 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | B | 8 | 222 | 990 | 1239 | 909 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | B | 9 | 145 | 731 | 1203 | 1281 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | B | 10 | 58 | 618 | 1079 | 1605 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | A | 1 | 2539 | 821 | – | – | – | – | – | – | – | – | – |
| 1 | A | 2 | 2105 | 1152 | 103 | – | – | – | – | – | – | – | – |
| 1 | A | 3 | 1625 | 1379 | 334 | 22 | – | – | – | – | – | – | – |
| 1 | A | 4 | 1092 | 1573 | 583 | 112 | 0 | – | – | – | – | – | – |
| 1 | A | 5 | 738 | 1627 | 750 | 245 | 0 | 0 | – | – | – | – | – |
| 1 | A | 6 | 533 | 1532 | 858 | 437 | 0 | 0 | 0 | – | – | – | – |
| 1 | A | 7 | 323 | 1144 | 1217 | 676 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | A | 8 | 239 | 975 | 1241 | 905 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | A | 9 | 181 | 711 | 1197 | 1271 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | A | 10 | 89 | 536 | 1142 | 1593 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | B | 1 | 2550 | 810 | – | – | – | – | – | – | – | – | – |
| 1 | B | 2 | 2098 | 1153 | 109 | – | – | – | – | – | – | – | – |
| 1 | B | 3 | 1557 | 1464 | 311 | 28 | – | – | – | – | – | – | – |
| 1 | B | 4 | 975 | 1686 | 587 | 112 | 0 | – | – | – | – | – | – |
| 1 | B | 5 | 640 | 1743 | 732 | 245 | 0 | 0 | – | – | – | – | – |
| 1 | B | 6 | 449 | 1620 | 896 | 395 | 0 | 0 | 0 | – | – | – | – |
| 1 | B | 7 | 242 | 1275 | 1197 | 646 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | B | 8 | 123 | 1152 | 1231 | 854 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | B | 9 | 86 | 809 | 1230 | 1235 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | B | 10 | 45 | 630 | 1162 | 1523 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-bid-long/bid02/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-bid-long/bid02/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
