# Search depth with 64 samples

## Final match outcomes

Training seeds 63, 64, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | averaged | 83.93 | 36.27% | 74.71% |
| v3a-20m | cards3 | 83.38 | 34.12% | 74.21% |
| v3a-20m | cards5 | 83.28 | 35.96% | 74.10% |
| v3a-20m | cards10 | 83.51 | 33.56% | 74.37% |

Paired differences with approximate 95% intervals across 400 deals, averaging the two fixed models within each deal.

### cards3 versus averaged
- -0.55 points [-1.07, -0.03]
- -2.15 percentage points of win share [-4.46, +0.17]

### cards5 versus averaged
- -0.65 points [-1.42, +0.11]
- -0.31 percentage points of win share [-3.45, +2.83]

### cards10 versus averaged
- -0.42 points [-1.50, +0.66]
- -2.71 percentage points of win share [-6.51, +1.09]

### cards5 versus cards3
- -0.10 points [-0.80, +0.59]
- +1.83 percentage points of win share [-1.05, +4.72]

### cards10 versus cards5
- +0.24 points [-0.73, +1.20]
- -2.40 percentage points of win share [-5.92, +1.13]

### cards10 versus cards3
- +0.13 points [-0.85, +1.12]
- -0.56 percentage points of win share [-4.17, +3.05]
