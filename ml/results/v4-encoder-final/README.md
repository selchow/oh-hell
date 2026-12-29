# Final V4 encoder comparison

Four matched seeds (55–58), 20M steps each, 96×2 strategy, single 256 scorer. Each row averages four seed means equally. The original 384×3 and six-way suit average use the same 20M weights. Values below are from the historical V3-A tournament with 2,000 matches per seed.

| Encoder | Seed 55 | Seed 56 | Seed 57 | Seed 58 | Points | Win share | Exact bids | Points in hands 7–10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 80.40 | 79.90 | 79.96 | 79.61 | 79.97 | 30.31% | 71.76% | 32.23 |
| 16 | 80.05 | 80.90 | 76.69 | 80.60 | 79.56 | 29.93% | 71.52% | 31.79 |
| 12 | 80.60 | 80.27 | 79.99 | 80.09 | 80.24 | 31.28% | 72.02% | 32.36 |
| 8 | 80.86 | 80.15 | 80.20 | 80.75 | 80.49 | 31.56% | 72.19% | 32.58 |
| Original | 79.51 | 80.11 | 79.59 | 79.69 | 79.73 | 29.40% | 71.35% | 32.07 |
| Averaged | 80.67 | 81.23 | 80.92 | 81.07 | 80.97 | 32.51% | 72.41% | 32.91 |

## Seed reports

| Width | Seeds 55–56 | Seeds 57–58 |
|---|---|---|
| 32 | [Screen](../v4-encoder-screen/e32/README.md) | [Confirmation](../v4-encoder-confirm/e32/README.md) |
| 16 | [Screen](../v4-encoder-confirm/e16/README.md) | [Confirmation](../v4-encoder-boundary/e16/README.md) |
| 12 | [Screen](../v4-encoder-boundary/e12/README.md) | [Confirmation](e12/README.md) |
| 8 | [Screen](../v4-encoder-boundary/e8/README.md) | [Confirmation](e8/README.md) |

## Direct comparisons on fresh deals

Seat-swapped games on 480 deals per training pair. Differences are first minus second. The 95% intervals reflect variation across deals after averaging seed pairs. Four seeds and multiple comparisons limit conclusions about future training runs.

| Pair | Points difference | Win share difference (pp) |
|---|---:|---:|
| [12 vs 16](e12/panel-vs-e16/README.md) | +1.72 [1.22, 2.22] | +3.55 [1.62, 5.49] |
| [12 vs 32](e12/panel-vs-e32/README.md) | +0.74 [0.24, 1.24] | +1.22 [−0.66, 3.10] |
| [8 vs 16](e8/panel-vs-e16/README.md) | +1.06 [0.55, 1.57] | +1.86 [0.08, 3.64] |
| [8 vs 32](e8/panel-vs-e32/README.md) | +0.51 [−0.02, 1.04] | +0.76 [−1.10, 2.62] |
| [8 vs 12](e8/panel-vs-e12/README.md) | −0.27 [−0.80, 0.25] | −0.78 [−2.68, 1.12] |

Recommend 12 as the working PPO baseline for its consistent modern panel performance against 16 and 32. Keep 8 as a close alternative. The direct comparison does not establish superiority. Both widths led 7♥ on all four final checkpoints. Width 8 discarded 2♠ on all four, width 12 on three. See [tactical review](tactics.md) for additional examples.
