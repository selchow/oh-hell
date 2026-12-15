# Oh Hell experiment log

[Roadmap](RESEARCH_ROADMAP.md) · [Detailed notes](PROJECT_CONTEXT.md#experiment-log) · [Methods](ml/EVALUATION.md)

Scores are points per ten-round match unless otherwise stated. Compare policies on the same deals and opponent lineup. A policy weight measures preference. A simulated make rate estimates how often the player hits their bid after a particular move.

## December 13, 2026 · From V2 to the frozen benchmark

| Question | What we observed | Takeaway |
|---|---|---|
| [How strong was V2?](ml/results/README.md) | 65.68 points against three heuristics. In self-play it took too many tricks in 25.71% of rounds and too few in 14.00%. | Investigate bidding and play separately. |
| [Can V2 recognize profitable discards?](ml/results/scenarios.json) | It gave 7♥ just 0.00024% weight. Forcing it made the bid 65.85% of the time versus 50.15% for 3♣. It also missed a guaranteed 2♠ discard. | Keep both hands as diagnostics. A single hand cannot measure overall strength. |
| [Do 12 opponent void flags help?](ml/results/v3a-fresh.json) | At 2M, V3-A gained 0.46 vs V2 bots and lost 0.73 vs heuristics relative to V2. Both intervals included zero. [Masking flags](ml/results/v3a-choices.json) changed 3,339 of 40,785 eligible plays. | The policy used the flags. One seed showed no consistent gain. |
| [Was the difference in bidding or play?](ml/results/phase-swap.json) | Swapping frozen policies against V2 gave +1.00 for bidding and −0.18 for play. The bidding advantage disappeared against heuristics. | No direct evidence that void flags improved bidding. They are inactive during bids. |
| [Was 2M enough?](ml/results/extended/README.md) | At 20M, seed 42 gained 8.79 points vs V2 bots and 7.67 vs heuristics over original V3-A. Better play accounted for much of the gain. It still missed both puzzles. | Freeze V3-A 20M for comparisons. Keep V2 in the browser. |

## December 14 · Exploration, speed and information

| Question | What we observed | Takeaway |
|---|---|---|
| [Higher early entropy and longer training](ml/results/entropy/README.md) | Seed 42 found both plays by 20M. Against V3-A it scored 80.33 at 20M, 82.66 at 50M and 82.71 at 60M. The [35 side-card variants](ml/results/entropy/trump-variants.json) switched together between 15M and 20M. | Improvement continued after entropy reached its floor. Causation remained uncertain. |
| [Can Python run faster?](PROJECT_CONTEXT.md#strategy-probe-and-python-throughput) | Cached card operations and cheaper encoding raised short-run throughput from about 3,400 to 4,080 steps/s with identical final policy weights. [Four trainers](ml/results/parallel.jsonl) delivered 11,509 total steps/s vs 4,118 for one. | Use four concurrent trainers for studies. Single-run speed remains a separate goal. |
| [Does early exploration replicate?](ml/results/entropy-pairs/README.md) | Four fresh pairs at 20M averaged +0.21 vs V3-A, 95% interval [−0.82, +1.24]. Only annealed seed 46 found 7♥. [Rank variations](ml/results/entropy-pairs/rank-probe.json) showed eight of ten policies almost never led any tested heart. | Keep annealing fixed for subsequent comparisons. Its benefit remains uncertain. |
| [Can we discover mistakes automatically?](ml/results/discovery60/README.md) | Screened 10,000 decisions, refined 200 and confirmed 24 alternatives with the 60M continuation. 23 also passed with V3-A continuing. | Reuse the full bank. The selected finalists overrepresent costly mistakes. |
| [Do higher/lower unseen counts help?](ml/results/v3b/README.md) | V3-B gained 0.25 vs V3-A bots over matched controls [−0.69, +1.19]. Hiding trained counts cost 5.35. Only 1/4 chose 7♥ and 0/4 retained 2♠. | Reliance on an input can coexist with little improvement over training without it. Retain the 475-input baseline. |

## December 15 · Architecture

[First study and raw reports](ml/results/architecture/README.md) · Four matched seeds, 20M steps each, 36,000 games. Against three frozen V3-A opponents, approximate 95% intervals reflect four training seeds on shared deals.

| Network | Points | Difference from baseline | Win share | 7♥ | Safe 2♠ |
|---|---:|---:|---:|---:|---:|
| 2 × 384 | 79.37 | Reference | 26.75% | 1/4 | 2/4 |
| 3 × 384 | 79.74 | +0.37 [−0.38, +1.11] | 29.82% | 4/4 | 3/4 |
| 2 × 512 | 79.31 | −0.06 [−0.97, +0.84] | 25.62% | 0/4 | 3/4 |

Every three-layer model retained 7♥ at all sampled checkpoints after first choosing it. The broader strength gain remains uncertain. No promotion.

**Running · [Depth sweep](ml/EVALUATION.md#depth-sweep).** Four fresh seeds for each of two through five layers. Record paired results, costs and retention here after evaluation.
