# Paired match results

480 deals per lineup, 2 model pairs. Win share splits ties. Margin is points minus the average opponent score. Direct games swap A and B on each deal.

| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |
|---|---|---:|---:|---:|---:|---:|---:|
| V3-A | A | 81.96 | 76.91 | +5.05 | 32.59% | 73.23% | 33.83 |
| V3-A | B | 81.67 | 76.83 | +4.84 | 30.80% | 73.14% | 33.45 |
| Plain 60M | A | 79.61 | 78.28 | +1.34 | 25.78% | 71.27% | 31.76 |
| Plain 60M | B | 78.74 | 78.57 | +0.17 | 23.68% | 70.70% | 31.09 |
| Averaged 60M | A | 79.05 | 79.38 | -0.33 | 22.40% | 70.82% | 31.54 |
| Averaged 60M | B | 78.85 | 79.19 | -0.34 | 23.12% | 70.80% | 31.07 |
| V4.8 | A | 78.46 | 74.58 | +3.88 | 34.32% | 70.25% | 30.73 |
| V4.8 | B | 78.44 | 74.44 | +4.00 | 31.61% | 70.43% | 30.59 |
| Mixed | A | 78.42 | 70.41 | +8.01 | 32.81% | 70.18% | 31.28 |
| Mixed | B | 78.08 | 70.08 | +8.00 | 32.55% | 70.06% | 30.82 |
| Direct | A | 77.75 | 76.34 | +1.41 | 26.26% | 69.75% | 30.23 |
| Direct | B | 76.91 | 76.62 | +0.29 | 26.91% | 69.16% | 29.45 |

## A minus B

Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. These do not cover training-seed uncertainty or adjust for multiple comparisons.

| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |
|---|---:|---:|---:|---:|
| V3-A | +0.29 [-0.54, +1.13] | +0.21 [-0.73, +1.15] | +1.79 [-1.16, +4.74] | +0.09 [-0.60, +0.79] |
| Plain 60M | +0.87 [+0.01, +1.74] | +1.16 [+0.18, +2.15] | +2.10 [-0.86, +5.06] | +0.57 [-0.15, +1.29] |
| Averaged 60M | +0.20 [-0.67, +1.07] | +0.01 [-0.95, +0.98] | -0.73 [-3.32, +1.86] | +0.02 [-0.70, +0.75] |
| V4.8 | +0.03 [-0.85, +0.90] | -0.11 [-1.11, +0.89] | +2.71 [-0.43, +5.85] | -0.18 [-0.90, +0.55] |
| Mixed | +0.34 [-0.47, +1.14] | +0.01 [-0.90, +0.92] | +0.26 [-2.88, +3.41] | +0.11 [-0.56, +0.79] |
| Direct | +0.84 [+0.11, +1.57] | +1.12 [+0.14, +2.10] | -0.65 [-3.29, +1.98] | +0.59 [-0.03, +1.21] |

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
| 0 | A | 1 | 2549 | 811 | – | – | – | – | – | – | – | – | – |
| 0 | A | 2 | 2067 | 1186 | 107 | – | – | – | – | – | – | – | – |
| 0 | A | 3 | 1514 | 1516 | 306 | 24 | – | – | – | – | – | – | – |
| 0 | A | 4 | 890 | 1766 | 587 | 111 | 6 | – | – | – | – | – | – |
| 0 | A | 5 | 628 | 1742 | 743 | 218 | 29 | 0 | – | – | – | – | – |
| 0 | A | 6 | 423 | 1621 | 917 | 325 | 74 | 0 | 0 | – | – | – | – |
| 0 | A | 7 | 283 | 1225 | 1218 | 469 | 165 | 0 | 0 | 0 | – | – | – |
| 0 | A | 8 | 180 | 1116 | 1221 | 593 | 250 | 0 | 0 | 0 | 0 | – | – |
| 0 | A | 9 | 134 | 874 | 1243 | 709 | 400 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | A | 10 | 66 | 691 | 1185 | 750 | 668 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | B | 1 | 2562 | 798 | – | – | – | – | – | – | – | – | – |
| 0 | B | 2 | 2112 | 1141 | 107 | – | – | – | – | – | – | – | – |
| 0 | B | 3 | 1653 | 1384 | 301 | 22 | – | – | – | – | – | – | – |
| 0 | B | 4 | 1044 | 1610 | 593 | 113 | 0 | – | – | – | – | – | – |
| 0 | B | 5 | 700 | 1668 | 734 | 258 | 0 | 0 | – | – | – | – | – |
| 0 | B | 6 | 502 | 1485 | 966 | 407 | 0 | 0 | 0 | – | – | – | – |
| 0 | B | 7 | 304 | 1136 | 1259 | 661 | 0 | 0 | 0 | 0 | – | – | – |
| 0 | B | 8 | 224 | 990 | 1238 | 908 | 0 | 0 | 0 | 0 | 0 | – | – |
| 0 | B | 9 | 145 | 733 | 1205 | 1277 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 0 | B | 10 | 58 | 624 | 1083 | 1595 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | A | 1 | 2611 | 749 | – | – | – | – | – | – | – | – | – |
| 1 | A | 2 | 2128 | 1131 | 101 | – | – | – | – | – | – | – | – |
| 1 | A | 3 | 1624 | 1374 | 343 | 19 | – | – | – | – | – | – | – |
| 1 | A | 4 | 1038 | 1600 | 605 | 117 | 0 | – | – | – | – | – | – |
| 1 | A | 5 | 686 | 1638 | 775 | 261 | 0 | 0 | – | – | – | – | – |
| 1 | A | 6 | 498 | 1446 | 956 | 460 | 0 | 0 | 0 | – | – | – | – |
| 1 | A | 7 | 295 | 1114 | 1250 | 701 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | A | 8 | 193 | 964 | 1286 | 917 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | A | 9 | 127 | 706 | 1279 | 1248 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | A | 10 | 58 | 492 | 1214 | 1596 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | B | 1 | 2549 | 811 | – | – | – | – | – | – | – | – | – |
| 1 | B | 2 | 2100 | 1151 | 109 | – | – | – | – | – | – | – | – |
| 1 | B | 3 | 1556 | 1465 | 310 | 29 | – | – | – | – | – | – | – |
| 1 | B | 4 | 976 | 1686 | 587 | 111 | 0 | – | – | – | – | – | – |
| 1 | B | 5 | 640 | 1744 | 732 | 244 | 0 | 0 | – | – | – | – | – |
| 1 | B | 6 | 452 | 1615 | 898 | 395 | 0 | 0 | 0 | – | – | – | – |
| 1 | B | 7 | 242 | 1279 | 1195 | 644 | 0 | 0 | 0 | 0 | – | – | – |
| 1 | B | 8 | 122 | 1151 | 1233 | 854 | 0 | 0 | 0 | 0 | 0 | – | – |
| 1 | B | 9 | 87 | 808 | 1230 | 1235 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 1 | B | 10 | 45 | 630 | 1165 | 1520 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checkpoints

- [Pair 0](0.json) · [Records](0.jsonl) · A `checkpoints/v4-bid-long/bid08/55/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/55/model_20000000.onnx`
- [Pair 1](1.json) · [Records](1.jsonl) · A `checkpoints/v4-bid-long/bid08/56/model_20000000.onnx` · B `checkpoints/v4-encoder-boundary/e12/56/model_20000000.onnx`
