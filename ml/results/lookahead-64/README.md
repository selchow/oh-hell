# Endgame lookahead at 60M

400 shared deals against three frozen V3-A opponents. Simulation uses the averaged player with 64 legal hidden deals per choice in the last three tricks.

## Final match outcomes

Training seeds 63, 64, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | averaged | 82.90 | 36.31% | 73.72% |
| v3a-20m | simulation | 83.14 | 37.42% | 73.86% |
| v3a-20m | original | 81.27 | 35.12% | 72.35% |

Changes vs averaging alone, with approximate 95% intervals over deals per fixed model. Both models use the same deals.

- [Seed 63](63.json) +0.43 points [-0.16, +1.03], 634 changes in 4815 searches.
- [Seed 64](64.json) +0.03 points [-0.61, +0.67], 665 changes in 4829 searches.
