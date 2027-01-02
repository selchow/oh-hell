# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.43 | 77.01 | +4.42 | 32.73% | 72.86% | 33.76 |
| V3-A | B | 81.67 | 76.83 | +4.84 | 30.80% | 73.14% | 33.45 |
| Plain 60M | A | 78.86 | 78.39 | +0.47 | 26.23% | 70.76% | 30.84 |
| Plain 60M | B | 78.74 | 78.57 | +0.17 | 23.68% | 70.70% | 31.09 |
| Averaged 60M | A | 78.80 | 79.08 | -0.28 | 21.86% | 70.73% | 30.93 |
| Averaged 60M | B | 78.85 | 79.19 | -0.34 | 23.12% | 70.80% | 31.07 |
| V4.8 | A | 78.35 | 74.30 | +4.05 | 32.41% | 70.32% | 30.27 |
| V4.8 | B | 78.44 | 74.44 | +4.00 | 31.61% | 70.43% | 30.59 |
| Mixed | A | 77.53 | 70.32 | +7.21 | 32.01% | 69.57% | 30.34 |
| Mixed | B | 78.08 | 70.08 | +8.00 | 32.55% | 70.06% | 30.82 |
| Direct | A | 77.30 | 76.44 | +0.86 | 25.74% | 69.48% | 29.60 |
| Direct | B | 77.23 | 76.46 | +0.77 | 26.87% | 69.44% | 29.70 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | -0.24 [-1.04, +0.56] | -0.42 [-1.32, +0.49] | +1.93 [-0.94, +4.80] | -0.27 [-0.94, +0.40] |
| Plain 60M | +0.12 [-0.75, +0.99] | +0.30 [-0.66, +1.26] | +2.55 [-0.44, +5.54] | +0.06 [-0.66, +0.79] |
| Averaged 60M | -0.05 [-0.93, +0.83] | +0.06 [-0.91, +1.03] | -1.27 [-4.01, +1.48] | -0.07 [-0.82, +0.67] |
| V4.8 | -0.09 [-1.00, +0.82] | +0.05 [-0.95, +1.05] | +0.80 [-2.26, +3.86] | -0.10 [-0.86, +0.66] |
| Mixed | -0.55 [-1.40, +0.31] | -0.79 [-1.70, +0.13] | -0.54 [-3.72, +2.64] | -0.49 [-1.20, +0.22] |
| Direct | +0.07 [-0.63, +0.77] | +0.09 [-0.84, +1.03] | -1.13 [-3.72, +1.46] | +0.04 [-0.55, +0.64] |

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
| 0 | A | 1 | 2578 | 782 | – | – | – | – | – | – | – | – | – |
| 0 | A | 2 | 2121 | 1135 | 104 | – | – | – | – | – | – | – | – |
| 0 | A | 3 | 1652 | 1370 | 311 | 27 | – | – | – | – | – | – | – |
| 0 | A | 4 | 1053 | 1626 | 552 | 129 | 0 | – | – | – | – | – | – |
| 0 | A | 5 | 714 | 1669 | 736 | 241 | 0 | 0 | – | – | – | – | – |
| 0 | A | 6 | 524 | 1499 | 915 | 422 | 0 | 0 | 0 | – | – | – | – |
| 0 | A | 7 | 346 | 1075 | 1285 | 654 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | A | 8 | 208 | 988 | 1252 | 912 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | A | 9 | 150 | 689 | 1276 | 1245 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | A | 10 | 69 | 560 | 1140 | 1591 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | B | 1 | 2561 | 799 | – | – | – | – | – | – | – | – | – |
| 0 | B | 2 | 2111 | 1142 | 107 | – | – | – | – | – | – | – | – |
| 0 | B | 3 | 1653 | 1384 | 301 | 22 | – | – | – | – | – | – | – |
| 0 | B | 4 | 1042 | 1608 | 597 | 113 | 0 | – | – | – | – | – | – |
| 0 | B | 5 | 701 | 1665 | 737 | 257 | 0 | 0 | – | – | – | – | – |
| 0 | B | 6 | 501 | 1483 | 968 | 408 | 0 | 0 | 0 | – | – | – | – |
| 0 | B | 7 | 303 | 1133 | 1264 | 660 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | B | 8 | 223 | 989 | 1241 | 907 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | B | 9 | 146 | 734 | 1201 | 1279 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | B | 10 | 58 | 623 | 1074 | 1605 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | A | 1 | 2545 | 815 | – | – | – | – | – | – | – | – | – |
| 1 | A | 2 | 2075 | 1181 | 104 | – | – | – | – | – | – | – | – |
| 1 | A | 3 | 1599 | 1406 | 343 | 12 | – | – | – | – | – | – | – |
| 1 | A | 4 | 1059 | 1584 | 616 | 101 | 0 | – | – | – | – | – | – |
| 1 | A | 5 | 677 | 1644 | 800 | 239 | 0 | 0 | – | – | – | – | – |
| 1 | A | 6 | 485 | 1454 | 1041 | 380 | 0 | 0 | 0 | – | – | – | – |
| 1 | A | 7 | 300 | 1070 | 1367 | 623 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | A | 8 | 185 | 917 | 1367 | 891 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | A | 9 | 135 | 671 | 1327 | 1227 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | A | 10 | 69 | 474 | 1284 | 1533 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | B | 1 | 2550 | 810 | – | – | – | – | – | – | – | – | – |
| 1 | B | 2 | 2098 | 1153 | 109 | – | – | – | – | – | – | – | – |
| 1 | B | 3 | 1557 | 1464 | 311 | 28 | – | – | – | – | – | – | – |
| 1 | B | 4 | 976 | 1683 | 590 | 111 | 0 | – | – | – | – | – | – |
| 1 | B | 5 | 638 | 1744 | 734 | 244 | 0 | 0 | – | – | – | – | – |
| 1 | B | 6 | 451 | 1620 | 893 | 396 | 0 | 0 | 0 | – | – | – | – |
| 1 | B | 7 | 242 | 1276 | 1198 | 644 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | B | 8 | 122 | 1151 | 1231 | 856 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | B | 9 | 86 | 809 | 1231 | 1234 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | B | 10 | 45 | 630 | 1164 | 1521 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-bid-early/bid04/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-bid-early/bid04/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
