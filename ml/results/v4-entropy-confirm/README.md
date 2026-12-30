# V4 entropy confirmation

[Seed 71](71.json) · [Seed 72](72.json) · [Seed 73](73.json) · [Seed 74](74.json)

## Final match outcomes

Training seeds 71, 72, 73, 74, weighted equally. Compare models facing the same three opponents. Tied winners split credit. Bid accuracy is the fraction of rounds where tricks taken equal the bid.

| Opponents | Model | Points per match | Win share | Bid accuracy |
|---|---|---:|---:|---:|
| v3a-20m | hold | 80.10 | 31.23% | 71.96% |
| v3a-20m | taper | 80.02 | 30.22% | 71.91% |
| v2 | hold | 78.17 | 48.24% | 70.41% |
| v2 | taper | 78.12 | 47.99% | 70.38% |
| heuristic | hold | 76.36 | 63.83% | 68.61% |
| heuristic | taper | 76.30 | 63.16% | 68.56% |

## Primary comparison

[Five outside lineups](primary.json) averaged equally over 1,920 fresh deals. A is taper and B is hold throughout the [panel](panel/README.md). Taper lost 0.30 points per match, with a 95% interval of −0.46 to −0.14 across deals and −0.66 to +0.06 across four training seeds. Direct games were scored separately. Keep the 0.005 baseline.

[Matched checkpoints](pair-checks.json) · [Confidence diagnostics](last-ten-diagnostics.json) · [Tactics](tactics.md) · [Study notes](../../../EXPERIMENT_LOG.md#entropy-confirmation)
