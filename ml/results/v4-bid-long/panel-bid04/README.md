# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 80.49 | 76.81 | +3.69 | 29.41% | 72.26% | 32.86 |
| V3-A | B | 81.67 | 76.83 | +4.84 | 30.80% | 73.14% | 33.45 |
| Plain 60M | A | 78.68 | 78.42 | +0.26 | 23.89% | 70.74% | 30.90 |
| Plain 60M | B | 78.74 | 78.57 | +0.17 | 23.68% | 70.70% | 31.09 |
| Averaged 60M | A | 78.24 | 79.27 | -1.03 | 22.66% | 70.38% | 30.56 |
| Averaged 60M | B | 78.85 | 79.19 | -0.34 | 23.12% | 70.80% | 31.07 |
| V4.8 | A | 78.11 | 74.66 | +3.44 | 29.88% | 70.20% | 30.27 |
| V4.8 | B | 78.44 | 74.44 | +4.00 | 31.61% | 70.43% | 30.59 |
| Mixed | A | 77.47 | 70.35 | +7.12 | 31.93% | 69.65% | 30.24 |
| Mixed | B | 78.08 | 70.08 | +8.00 | 32.55% | 70.06% | 30.82 |
| Direct | A | 76.94 | 76.39 | +0.55 | 25.26% | 69.29% | 29.39 |
| Direct | B | 76.90 | 76.41 | +0.49 | 26.44% | 69.16% | 29.49 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -1.18 [-1.99, -0.37] | -1.15 [-2.09, -0.22] | -1.39 [-4.30, +1.52] | -0.88 [-1.56, -0.19] |
| Plain 60M | -0.06 [-0.95, +0.82] | +0.09 [-0.91, +1.08] | +0.21 [-2.79, +3.21] | +0.04 [-0.70, +0.78] |
| Averaged 60M | -0.61 [-1.48, +0.27] | -0.69 [-1.69, +0.31] | -0.47 [-3.28, +2.34] | -0.43 [-1.17, +0.32] |
| V4.8 | -0.33 [-1.24, +0.58] | -0.55 [-1.58, +0.47] | -1.74 [-4.78, +1.30] | -0.23 [-1.00, +0.54] |
| Mixed | -0.61 [-1.52, +0.31] | -0.88 [-1.88, +0.13] | -0.62 [-3.85, +2.60] | -0.42 [-1.19, +0.36] |
| Direct | +0.05 [-0.71, +0.80] | +0.06 [-0.95, +1.07] | -1.18 [-3.98, +1.62] | +0.12 [-0.52, +0.77] |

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
| 0 | A | 1 | 2621 | 739 | – | – | – | – | – | – | – | – | – |
| 0 | A | 2 | 2154 | 1103 | 103 | – | – | – | – | – | – | – | – |
| 0 | A | 3 | 1665 | 1353 | 329 | 13 | – | – | – | – | – | – | – |
| 0 | A | 4 | 1066 | 1582 | 609 | 103 | 0 | – | – | – | – | – | – |
| 0 | A | 5 | 710 | 1652 | 770 | 228 | 0 | 0 | – | – | – | – | – |
| 0 | A | 6 | 544 | 1463 | 974 | 379 | 0 | 0 | 0 | – | – | – | – |
| 0 | A | 7 | 342 | 1157 | 1239 | 622 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | A | 8 | 253 | 963 | 1298 | 846 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | A | 9 | 167 | 746 | 1274 | 1173 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | A | 10 | 87 | 594 | 1138 | 1541 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | B | 1 | 2560 | 800 | – | – | – | – | – | – | – | – | – |
| 0 | B | 2 | 2112 | 1141 | 107 | – | – | – | – | – | – | – | – |
| 0 | B | 3 | 1654 | 1384 | 299 | 23 | – | – | – | – | – | – | – |
| 0 | B | 4 | 1043 | 1605 | 599 | 113 | 0 | – | – | – | – | – | – |
| 0 | B | 5 | 698 | 1668 | 736 | 258 | 0 | 0 | – | – | – | – | – |
| 0 | B | 6 | 500 | 1482 | 971 | 407 | 0 | 0 | 0 | – | – | – | – |
| 0 | B | 7 | 303 | 1132 | 1263 | 662 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | B | 8 | 223 | 989 | 1240 | 908 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | B | 9 | 145 | 732 | 1203 | 1280 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | B | 10 | 58 | 622 | 1075 | 1605 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | A | 1 | 2648 | 712 | – | – | – | – | – | – | – | – | – |
| 1 | A | 2 | 2121 | 1162 | 77 | – | – | – | – | – | – | – | – |
| 1 | A | 3 | 1662 | 1368 | 324 | 6 | – | – | – | – | – | – | – |
| 1 | A | 4 | 1061 | 1616 | 586 | 97 | 0 | – | – | – | – | – | – |
| 1 | A | 5 | 715 | 1636 | 775 | 234 | 0 | 0 | – | – | – | – | – |
| 1 | A | 6 | 524 | 1462 | 984 | 390 | 0 | 0 | 0 | – | – | – | – |
| 1 | A | 7 | 327 | 1094 | 1322 | 617 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | A | 8 | 204 | 926 | 1351 | 879 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | A | 9 | 161 | 686 | 1258 | 1255 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | A | 10 | 69 | 468 | 1181 | 1642 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | B | 1 | 2548 | 812 | – | – | – | – | – | – | – | – | – |
| 1 | B | 2 | 2099 | 1152 | 109 | – | – | – | – | – | – | – | – |
| 1 | B | 3 | 1556 | 1465 | 311 | 28 | – | – | – | – | – | – | – |
| 1 | B | 4 | 976 | 1685 | 587 | 112 | 0 | – | – | – | – | – | – |
| 1 | B | 5 | 638 | 1745 | 734 | 243 | 0 | 0 | – | – | – | – | – |
| 1 | B | 6 | 450 | 1618 | 896 | 396 | 0 | 0 | 0 | – | – | – | – |
| 1 | B | 7 | 242 | 1276 | 1196 | 646 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | B | 8 | 122 | 1152 | 1233 | 853 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | B | 9 | 87 | 809 | 1230 | 1234 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | B | 10 | 45 | 630 | 1164 | 1521 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-bid-long/bid04/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-bid-long/bid04/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
