# Averaging all six side-suit arrangements at 60M

## Final match outcomes

Training seeds 63, 64, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | original | 82.56 | 35.83% | 73.56% |
| v3a-20m | averaged | 83.54 | 37.77% | 74.41% |

Paired points on 1,000 shared deals per seed. Intervals describe deal variation for each frozen model.

- [Seed 63](63.json) +0.770 [+0.04, +1.50]
- [Seed 64](64.json) +1.181 [+0.46, +1.90]
