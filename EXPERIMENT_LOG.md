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

## December 16 · Depth sweep

[Scores and raw reports](ml/results/depth/README.md) · [Design](ml/EVALUATION.md#depth-sweep). Four fresh seeds 47–50. Each run used 384 units per layer and 20M steps. Scores below are against three frozen V3-A opponents. Time averages the training logs at 20M with up to four concurrent trainers.

| Layers | Points | Win share | First sampled 7♥ by seed (M steps) | Safe 2♠ at 20M | Mean minutes |
|---|---:|---:|---|---:|---:|
| 2 | 79.99 | 30.51% | 15, 15, 20, never | 2/4 | 134 |
| 3 | 79.89 | 31.21% | 10, 10, 10, 10 | 2/4 | 162 |
| 4 | 78.56 | 29.72% | 5, 5, 5, 10 | 4/4 | 184 |
| 5 | 77.15 | 25.98% | 2, 5, 5, 2 | 3/4 | 212 |

Every model that chose 7♥ kept it at subsequent sampled checkpoints. Three minus two layers averaged −0.10 points [−1.08, +0.87]. Four and five lost to two on points for every seed against V3-A. No architecture promotion.

Exploratory breakdown of the raw V3-A tournaments shows 2.19 of the 2.84 points lost by five layers came from rounds with 7–10 cards. Overtricks increased from 17.39% to 19.38%, undertricks from 11.10% to 11.23%. Average bids fell from 1.290 to 1.258. A phase swap could separate bidding from play. This study leaves longer training and residual connections open.

**Working baseline decision.** Use plain 3×384 for future research comparisons given similar match points to two layers and earlier 7♥ choices. Keep the benchmark and browser models frozen. Longer training and additional depth remain open questions.

## December 16 · Residual connections

[Report and raw pairs](ml/results/residual/README.md) · [Protocol](ml/EVALUATION.md#residual-connections). Four seeds per depth, 20M steps each. Against frozen V3-A on fresh deals, approximate 95% intervals use four training seeds. Puzzle counts show plain → residual at 20M.

| Layers | Plain | Residual | Δ points [95%] | 7♥ | Safe 2♠ |
|---|---:|---:|---|---|---|
| 3 | 78.90 | 79.13 | +0.22 [−1.50,+1.95] | 4 → 2 | 2 → 3 |
| 4 | 77.58 | 77.50 | −0.08 [−0.71,+0.55] | 4 → 4 | 4 → 4 |
| 5 | 76.47 | 77.31 | +0.84 [−0.46,+2.14] | 4 → 4 | 3 → 3 |

Five layers gained 1.05 points against V2 and 0.95 against heuristics. All four five-layer residual models led 7♥ by 10M after only two at 5M. The [early preview](ml/results/residual-preview-d5-5m.json) used separate deals. Keep plain three as the working baseline. A longer training budget remains untested for these configurations.

## December 17 · Long architecture comparison

[Report and raw data](ml/results/long60/README.md) · [Protocol](ml/EVALUATION.md#long-architecture-comparison). Seeds 51–52, 60M steps each. Mean points on 3,000 fresh final deals per lineup.

| Configuration | Frozen V3-A | V2 | Heuristics | Mean training time |
|---|---:|---:|---:|---:|
| Plain three | 81.37 | 79.24 | 76.03 | 9h08 |
| Residual five | 80.09 | 78.66 | 75.75 | 11h51 |

Plain three led on points for both seeds in each lineup. Against V3-A its win share was 32.99% vs 30.60%. Rounds of 7–10 cards accounted for 0.92 of the 1.28 point gap. On separate curve deals both improved from 20M to 60M (+2.39 and +2.13). Residual five first chose 7♥ earlier on both seeds and all four retained it. Only seed 51 retained the safe discard at 60M for both architectures. Two seeds limit generalization. Choose plain three for further research. [Two intermediate exports](ml/results/long60/parity52.json) required extra checks after tiny numerical mismatches. All final exports passed.

## December 17 · Speed of one three-layer trainer

[Benchmark protocol](ml/EVALUATION.md#single-run-speed-profile) · [Raw results](ml/results/rollout-profile.jsonl). One third of neural opponent decisions were forced. Bypassing their network while preserving the draw raised throughput 14.5% with matching final weights in two short tests. Directly taking forced moves and batching 32 environments gave 34.6% more steps/s (3,297 → 4,439), changing trajectories. Validate game strength and sustained throughput before changing training defaults.

### Forced opponent moves enabled

[Two-seed measurements](ml/results/forced.jsonl) · [Protocol](ml/EVALUATION.md#forced-opponent-moves). Skipping opponent observation and inference on forced moves while preserving sampling increased eight-environment throughput 13.8% with identical policy and value weights after 73,728 steps per run. Larger batches reached 4,593 steps/s at 32 environments and 4,709 at 64 in shorter tests. Retain eight until strength is validated.

## December 18 · Eight vs 32 environments

[Report and raw data](ml/results/env-count/README.md) · [Protocol](ml/EVALUATION.md#environment-count-comparison). Four matched 20M seed pairs with identical rollout sizes and the forced opponent shortcut. Timing includes periodic checks under concurrent load.

| Environments | Mean minutes | Points vs V3-A | vs V2 | vs heuristics | 7♥ at 20M | Safe 2♠ at 20M |
|---|---:|---:|---:|---:|---:|---:|
| 8 | 148.74 | 79.66 | 77.45 | 74.54 | 4/4 | 3/4 |
| 32 | 130.34 | 79.90 | 77.84 | 74.98 | 4/4 | 3/4 |

All four pairs trained faster at 32, saving 12.4% overall. Mean win share was 0.75 percentage points higher against V3-A. Mean score difference +0.25 [−0.78,+1.27] across four training seeds. No clear strength loss or gain. All 32-environment models chose 7♥ by 10M and kept it. Recommend testing future speed changes at 32 while preserving eight for matched historical comparisons.

### Batched opponents • 2026-12-18

[Raw timing data](ml/results/opponent-batches.jsonl) · [Protocol](ml/EVALUATION.md#batched-opponent-inference). Grouping simultaneous decisions by frozen snapshot increased mean throughput from 4,036 to 4,644 steps/s (+15.1%) in two short single-trainer tests at 32 environments. [Full study](ml/results/batched/README.md) on four seed pairs at 20M showed 130.34 vs 128.76 minutes (1.2% less time) under different concurrent workloads. Against frozen V3-A, batching averaged 79.59 vs 80.13 points, Δ −0.54 [−2.02,+0.93]. Win share fell 1.25 percentage points. All three lineups had lower average points but intervals included zero. The 10k decision bank and final puzzle counts were similar. Keep batching opt-in. Check full-pool batch sizes and sustained throughput under identical load.

### Multicore simulation • 2026-12-18

[Screen](ml/results/multicore.jsonl) · [Full pool](ml/results/multicore-full.jsonl) · [Protocol](ml/EVALUATION.md#multicore-simulation). One learner, 32 games, seeds 61 and 62 in opposite orders. Mean steps/s for 0/1/2/4/6/8 workers were 4,037 / 3,647 / 4,923 / 5,470 / 5,209 / 4,552. Four led on both seeds.

With 20 preloaded opponents, four workers increased throughput from 3,880 to 5,188 steps/s (+33.7%). Over 98,304 timed steps per seed, collection fell from 16.27 to 9.74 seconds and updates took 9.08 vs 9.21 seconds. Total timed training fell 25.2%, whole benchmark wall time fell 19.5% including startup. Short tests with compressed schedules cannot establish sustained speed or playing strength. Keep workers opt-in until matched long runs.

### Matched multicore results • 2026-12-19

[Report and four raw pairs](ml/results/multicore/README.md) · [Protocol](ml/EVALUATION.md#paired-multicore-training-at-20m). All eight exits successful, 40 ONNX hashes verified, no parity warnings. Across seeds 55–58, time including post-training checks fell from 96.10 to 82.36 min (14.3%). Four workers led all pairs on speed. Against V3-A they averaged +0.49 points at 10M and −0.027 [−0.36,+0.30] at 20M. Final V2 delta −0.088 [−0.46,+0.28], heuristic +0.182 [−0.06,+0.42]. Intervals over four seeds on shared deals. Win share changes in percentage points were −0.27, −0.86 and +0.68 respectively. Decision bank delta +0.0025 points per position. At 20M all eight led 7♥, four workers chose 2♠ in 4/4 vs serial 3/4. Recommend four workers for one learner at a time. Concurrent throughput remains untested.

### Plain depth 60M interim • 2026-12-20

[Seed 63 raw report](ml/results/depth60/63.json). Independent V3-A scores for 3/4/5 layers were 81.82/81.38/80.58 after 3.89/4.81/5.64 hours. Four and five selected 7♥ earlier than three on this deal. Five narrowed the gap on the fixed learning curve but trailed three across all three final lineups. One completed seed, replication pending.

### Plain depth at 60M complete • 2026-12-21

[Combined results](ml/results/depth60/comparison.md) · [Seed 63](ml/results/depth60/63.json) · [Seed 64](ml/results/depth60/64.json). Six successful exits, 54 ONNX hashes verified, zero parity warnings. Three/four/five layers against frozen V3-A on independent final deals averaged 81.96/81.37/80.61 points, 34.48/32.82/31.93% win share and 73.12/72.72/72.05% exact bids. Three led all three metrics against all lineups on average, and beat five on the decision bank on both seeds. Five narrowed the fixed-deal points deficit from 3.00 at 20M to 1.00 at 60M. Both five-layer runs kept both puzzle choices from 5M onward. Mean hours 3.36/4.25/5.62, with substantial timing variation. Two seeds and one schedule limit generalization. Recommend plain 3×384 for the next round-level information experiment.

### Opponent card history complete • 2026-12-21

[Results and four seed reports](ml/results/history-restart1/README.md) · [Protocol](ml/EVALUATION.md#opponent-card-history). All four restart runs exited successfully. Verified 20 new and 20 control model hashes with zero new parity flags. At 20M the 631-input policy scored lower in all 12 seed/lineup comparisons. Against V3-A, baseline vs history averaged 79.43 vs 77.72 points, 29.70% vs 26.07% win share and 71.14% vs 69.81% exact bids. History minus baseline −1.71 [−1.91, −1.51] points over four seeds on shared deals. Hands 7–10 accounted for 1.24 of the gap. Excess tricks rose from 18.02% to 19.36%, shortfalls stayed near 10.84%. Hiding history helped all four seeds by +0.47 [+0.11,+0.84] on average. The 10M deficit was 2.52 on separate deals. Both the 7♥ and 2♠ choices declined from 4/4 to 3/4 and 1/4 respectively. The decision bank favored baseline on all seeds. Keep 475 inputs. This comparison also changes initialization and parameter count. Masking tests sensitivity and cannot explain the cause.

### Non-trump suit symmetry • 2026-12-21

[Diagnostic](ml/check_suit_symmetry.py) · [Raw counts and hashes](ml/results/suit-swap-20m-detail.json). Replayed 10,000 non-forced card decisions from the discovery60 bank with canonical non-trump suits 1 and 2 swapped throughout. Inverted the swap before comparing greedy moves. Checked legal sets, player and trick counts. Across seeds 55–58 at 20M, baseline/history changed 23.48%/26.13% of choices. On 5,027 positions with a single legal suit, ranks changed 21.02%/24.46%. On 4.16%/5.43% of all positions both different choices had at least 80% policy probability. These are sensitivity measures on one bank and one swap, with no estimate of point loss. Cards may be strategically equivalent. No hidden-deal rollout labels were used.

### Six-way suit averaging • 2026-12-22

[Report and per-seed data](ml/results/suit-average-60m/README.md) · [Evaluator](ml/evaluate_suit_average.py) · [Timing](ml/results/suit-average-60m/timings-us.json). Frozen plain-three 60M seeds 63/64 against three V3-A 20M opponents on the same 1,000 fresh deals starting at 1,170,000. Map six permutations of non-trumps back to original actions, mask, softmax per row and average probabilities. Greedy play with first-index tie breaking. Points 82.56 → 83.54, split win share 35.83% → 37.77%, bids made 73.56% → 74.41%. Paired differences +0.770 and +1.181. Intervals cover deals only. Median local CPU time per choose call 25.7 → 58.5 μs (seed 63, first 1,000 bank decisions, six alternating passes after 50 warmups). No training or browser changes. Supports testing shared suit encoders, without establishing training efficiency or a causal mechanism.

### V4 throughput screen • 2026-12-22

[Benchmark](ml/benchmark_v4.py) · [Raw results](ml/results/v4-timing.jsonl).
The original averaged 6,516 steps/s and V4 4,732 (27.4% lower throughput)
on seeds 65–66 in reverse orders. Each mode timed 40,960 steps per seed
after an 8,192-step warmup with frequent snapshots, four workers and 32
games. V4 has 801,305 trainable policy and value parameters vs 981,568.
These short runs measure speed only. The matched strength study is underway.

### V4 interim • 2026-12-22

[Seed 55](ml/results/v4-suits/55.json). At 20M against V3-A, original / V4 / averaged scored 79.15 / 76.45 / 80.99 with 28.35 / 25.12 / 32.32% win share and 70.83 / 68.88 / 72.38% bids made. Hands 7–10 accounted for 2.00 of V4’s 2.70 point deficit. On different 10M deals V4 trailed original by 4.93. One completed seed, no architecture decision.

### V4 shared suits complete • 2026-12-23

[Combined results and four seed reports](ml/results/v4-suits/README.md) · [Protocol](ml/EVALUATION.md#v4-shared-suits). Four zero exits, 20 new exports and 20 controls verified, zero parity flags. Mean training command 73.63 min. At 20M averaged > original > V4 by points across all 12 seed/lineup comparisons. Against V3-A, original/V4/averaged scored 79.69/75.99/81.20, win shares 29.31/24.23/32.13%, exact bids 71.28/68.48/72.56%. V4 minus original −3.70 [−5.28,−2.11] points across four training seeds on fixed deals. Hands 7–10 accounted for −2.55. Taking too many tricks rose from 18.09% to 20.05%. At 10M V4 trailed by 4.05 on different deals. All eight chose 7♥ by 20M, original 4/4 and V4 3/4 chose 2♠. The bank favored original on all seeds. Keep plain three as control and include averaged inference as a benchmark. Proposed diagnostic: cross original and V4 bidders and players before changing architecture. No promotion.

### V4 bidding and play swap • 2026-12-23

[Report and four seed pairs](ml/results/v4-swap/README.md) · [Protocol](ml/EVALUATION.md#v4-bidding-and-play-swap). All 32,000 matches completed and both unchanged controls reproduced. Original and V4 bidders agreed on 85.69% of rounds. Switching to V4 averaged −0.62 points [−1.45,+0.20] for bidding and −3.07 [−4.43,−1.72] for play against V3-A. The play loss was larger on all four seeds. Interaction +0.40 points. Estimated share of total deficit from play is 83% when averaging both settings of the other phase. This localizes a weakness to the play policy, without identifying its architectural cause.

### Card scorer width preview • 2026-12-23

[Seed 55, 15M](ml/results/card256-preview-55-15m.json). At 500 shared V3-A deals from 1,220,000 the 128/256 scorers averaged 73.98/74.27 points, 21.90/19.50% win share and 67.06/67.22% exact bids. Paired points +0.29 [−1.23,+1.81] over deals. Both picked 7♥ and A♥ at 15M. Exploratory, one training seed. Separate deals from scheduled evaluations.

### V4 card scoring width complete • 2026-12-23

[Full comparison and four seed reports](ml/results/v4-card256/README.md) · [Protocol](ml/EVALUATION.md#v4-card-scoring-width). Four successful exits, verified 20 new and 40 control hashes, no new parity warnings. At 20M the 256-wide scorer beat 128 in points in all 12 seed/lineup comparisons. Against V3-A, 76.01 → 77.09 points (+1.081, approximate 95% interval +0.36 to +1.80 across four seeds on fixed deals), 24.18 → 25.91% win share, 68.55 → 69.39% exact bids. Hands 7–10 contributed +0.80. Excess tricks fell 19.95 → 19.05%. Gains vs V2 (+0.37) and heuristic (+0.42) were smaller. The 256 variant trailed original by 2.68 points and averaged original by 4.52 vs V3-A. Bank improved on all four seeds, 7♥ stayed 4/4 and 2♠ fell from 3/4 to 2/4 at 20M. Training averaged 93.71 min vs prior V4 73.63 under different workloads. Proposed next comparison: 128 vs 64 suit features at fixed 256 card width. No promotion.

### V4.2 complete • 2026-12-24

[Table and seed reports](ml/results/v4-suit128/README.md) · [Protocol](ml/EVALUATION.md#v42-suit-encoder-width). Four zero exits, 20 exports without parity flags and all 80 checkpoint hashes verified. At 20M the 128-wide suit encoder lost on points to V4.1 in all 12 seed/lineup pairs. Against V3-A, V4.1 → V4.2 was 76.75 → 75.19 points, 25.12 → 22.21% win share and 69.16 → 67.81% bids made. Paired difference −1.564 [−2.40,−0.73] across four training seeds on fixed deals. Hands 7–10 contributed −0.96. V2 and heuristic differences −1.41 and −1.22. Both puzzle choices correct on all four V4.2 seeds at 20M, but all four lost on the fixed decision bank. Training averaged 93.47 min. Keep V4.1 as the V4 reference. No promotion. A possible next test is a second 64-wide encoder layer before pooling.

### Endgame simulation pilot • 2026-12-24

[Method](ml/EVALUATION.md#endgame-lookahead) · [16 samples and raw reports](ml/results/lookahead-16/README.md) · [64 samples and raw reports](ml/results/lookahead-64/README.md). Plain three 60M seeds 63 and 64 shared 400 matches against V3-A. Original scored 81.27 points, 35.12% win share and 72.35% exact bids. Six-way averaging reached 82.90, 36.31% and 73.72%. Adding search in the last three tricks gave 82.60, 35.67% and 73.41% at 16 samples. The exploratory follow-up at 64 on the same deals gave 83.14, 37.42% and 73.86%. Search averaged 4.8 and 18.1 ms per eligible decision respectively. All per-seed paired 95% intervals for points and win share versus averaging include zero. Simulation assumes V3-A opponents and uniform legal hidden hands. Test 64 on new deals before drawing conclusions.

[Middle trump diagnostic](ml/results/lookahead-16/trump-diagnostic.json) used 1,024 shared allocations. Both averaged models already led 7♥. It made the bid 709 times versus 480 for 3♣ and 459 for 5♠.

### Full-round simulation timing • 2026-12-24

[Raw timings](ml/results/lookahead-full-timing.json) · [Method](ml/EVALUATION.md#full-round-timing). Two 60M models on eight shared deals, one searching seat with 64 samples and unchanged bidding. Across 16 matches, 559 searches, mean match time 3.92 seconds. Decisions with five and ten cards averaged 110 and 369 ms respectively. A two-worker 400-match study per model would take roughly 26 minutes for the full search arm under similar load. Timing only. Test strength separately against averaging and three-card search.

### Search depth and V4 screen complete • 2026-12-24

[Search results](ml/results/search-depth-64/README.md) · [63](ml/results/search-depth-64/63.jsonl) · [64](ml/results/search-depth-64/64.jsonl). Verified 3,200 matches on 400 shared deals. Against V3-A, averaging alone scored 83.93 with 36.27% win share and 74.71% exact bids. At 64 samples the 3, 5 and 10 card limits scored 83.38, 83.28 and 83.51. All win share intervals versus averaging included zero. The three-card point difference was −0.55 [−1.07, −0.03] before accounting for multiple comparisons. Full search changed 8,281 of 27,407 eligible decisions. No consistent gain. The scheduler retried after completion and the existing directory guard prevented overwrites. Removed the registration.

[V4 results](ml/results/v4-screen/README.md) · [55](ml/results/v4-screen/55.json) · [56](ml/results/v4-screen/56.json). All four 20M jobs exited successfully. Verified ONNX hashes and reviewed 20 export checks. V4.3 lost 1.90 and 1.43 points against V3-A relative to V4.1. V4.4 changed by +1.25 and −0.26. Compact led V4 variants on average across each opponent lineup but remained behind the averaged original. Confirm with more seeds.


### Compact strategy baseline • 2026-12-24

[Seed 55](ml/results/v4-screen/55.json) and [seed 56](ml/results/v4-screen/56.json) scored +1.526 and +0.056 points against V3-A at 10M for V4.4 versus V4.1. Most of the average gain came from one seed at both checkpoints. Use V4.4 as a working control for pooling experiments. Faster learning remains a hypothesis.

### Four-seed V4.4 and V4.5 comparison • 2026-12-25

[Results and four raw reports](ml/results/v4-pooling-four/README.md) · [Protocol](ml/EVALUATION.md#four-seed-pooling-comparison). All six overnight jobs exited successfully. Checked ONNX hashes and 30 new export checks without warnings. At 20M against V3-A, V4.1 scored 76.64, compact V4.4 scored 77.40 and V4.5 scored 76.62. Compact minus V4.1 averaged +0.75 points (approximate 95% interval −0.40 to +1.90) and pooling minus compact averaged −0.78 (−2.88 to +1.33). Compact led V4 variants on average points against all three lineups. Recorded mean training minutes were 93.7, 69.9 and 71.8 respectively under potentially different loads. V4.5 chose 7♥ at 2M on all four seeds versus one for compact, but both reached four by 20M. Keep compact as the V4 baseline. Early recognition on a single hand did not predict a broader gain.

### V4.6 and V4.7 strategy width • 2026-12-25

[Table](ml/results/v4-strategy/README.md) · [55](ml/results/v4-strategy/55.json) · [56](ml/results/v4-strategy/56.json). Four zero exits, 20 export checks without warnings, ONNX hashes verified. At 20M against V3-A, widths 384, 256, 192 and 128 averaged 77.04, 77.53, 78.06 and 78.22 points in 85.9, 70.7, 64.3 and 59.1 training minutes on these two seeds. Historical wall times can reflect load. Width 128 gained 0.47 and 0.90 points over 256. Hands 7–10 accounted for 0.63 of the 0.68 mean gain. Both 128 runs chose 7♥ at 20M. Width 192 led V4 on points at 10M. Two seeds cannot resolve the small gap between 128 and 192. Confirm 128 against 256 on additional seeds.

### V4.7 confirmation and narrower widths • 2026-12-26

[Full table](ml/results/v4-narrow-restart/README.md) · [55](ml/results/v4-narrow-restart/55.json) · [56](ml/results/v4-narrow-restart/56.json) · [57](ml/results/v4-narrow-restart/57.json) · [58](ml/results/v4-narrow-restart/58.json). Six successful 20M runs including preserved 57 and restarted 58. Verified ONNX hashes and 30 export checks without warnings. Against V3-A, 128 gained 0.86 points over 256 across four seeds (approximate 95% interval +0.35 to +1.37 on fixed deals). On 55 and 56, widths 128, 96 and 64 averaged 78.22, 78.78 and 77.90 points in 59.1, 56.3 and 53.8 minutes. Width 96 changed points by −0.08 and +1.21 versus 128. Width 64 placed last among these three on seed 55 and first on 56. Confirm before inferring a minimum useful width.

### V4.8 cost versus plain three • 2026-12-26

[Plain three timing](ml/checkpoints/multicore/wall-seconds.json) · [V4.8 timing](ml/checkpoints/v4-narrow-restart/wall-seconds.json) · [Matched outcomes](ml/results/v4-narrow-restart/README.md). Counted trainable parameters in the saved 20M policies for seeds 55 and 56 using workers4 and w96. Plain 384×3 has 981,568 total and 502,719 actor parameters. V4.8 has 130,201 total and 87,992 actor parameters. Recorded mean time with four workers and 32 environments was 83.41 versus 56.29 minutes. Runs occurred at different times, so load may differ. Equal-time playing strength remains untested.

### Four-seed strategy width confirmation • 2026-12-26

[Table](ml/results/v4-narrow-four/README.md) · [55](ml/results/v4-narrow-four/55.json) · [56](ml/results/v4-narrow-four/56.json) · [57](ml/results/v4-narrow-four/57.json) · [58](ml/results/v4-narrow-four/58.json). Four new jobs exited successfully, with 20 new export checks and no warnings. Verified ONNX hashes. On 2,000 shared matches per seed against V3-A at 20M, widths 128, 96 and 64 averaged 78.26, 78.55 and 77.94 points in 59.64, 56.28 and 55.06 training minutes. Width 96 led each rival on two seeds. Its approximate 95% intervals for point gains across fixed deals include zero against both. Width 64 had the largest observed variation. Favor 96 for iteration. Plain three averaged 79.73 in 82.36 minutes. Equal-time strength remains untested.

### V4.8 bid illustration • 2026-12-26

[Positions and weights](ml/results/v48-bid-example.json). At 20M on seed 55, changing only the acting player's bid from one to two in the middle-trump example shifted 7♥ from 87.44% to 0.24% policy weight. This illustrates context dependence on one hand. No rollout strength claim.

### Modern evaluation pilot • 2026-12-26

[Tables and paired raw records](ml/results/panel-v48/README.md) · [Protocol](ml/EVALUATION.md#modern-opponent-panel). V4.8 and original 384×3 at 20M on seeds 55 and 56, 480 new deals across six lineups, 11,520 matches including seat swaps. Direct V4.8 minus original was +0.77 points [−0.10, +1.65] and +1.85 win-share percentage points [−0.89, +4.59]. Against three averaged 60M agents, −0.69 points and −1.61 percentage points. No decisive winner. Intervals cover deals for frozen models.

[Tactical review](ml/results/panel-bank-v1/README.md) · [Screen](ml/results/panel-bank-v1/screen.jsonl) · [Validation](ml/results/panel-bank-v1/confirmed.json). Of 24 legacy examples, four V4.8 seeds repeated the old choice unanimously in three and never repeated it in nine. From 1,200 fresh positions, eight of 12 selected alternatives passed under both continuations. All four V4.8 agents ducked in case 628. Case 596 was specific to seed 55 among those four. These selected cases cannot establish error rates.

### PPO diagnostics smoke test • 2026-12-26

[20 sampled updates](ml/results/diagnostics-demo/sample.jsonl) · [Dashboard](ml/diagnostics.html) · [Reproduction](ml/EVALUATION.md#training-diagnostics). V4.8 seed 55 at 163,840 steps, with shortened schedules and in-process simulation. From the first to last sampled rollout, favorite-action probability rose from 20.1% to 78.1% for bids and 35.8% to 55.0% for card play, excluding forced actions. Critic explained variance moved from −2.20 to +0.32. These describe learning signals, not match strength. A separate 16,384-step test produced identical policy weights with diagnostics enabled and disabled.

### First full PPO diagnostics • 2026-12-26

[Seed 55 evaluation](ml/results/v4-scorer/55.json) · [Local telemetry](ml/checkpoints/v4-scorer/card512/55/model.diagnostics.jsonl). Only the 512 scorer has a complete trace so far. Comparing the ten samples ending near 2M and 20M, favorite-bid probability averaged 93.7% then 96.1% and favorite-card probability 81.7% then 87.5%. Near-cap gradient frequency rose from 51.7% to 92.9% while approximate KL fell from 0.0175 to 0.0027. Post-clip norms cannot establish instability. Seed 55 preferred 7♥ at 2M, 15M and 20M but switched to 5♠ at 5M and 10M. Compare other traces before attributing these changes to training settings.

### Gradient instrumentation check • 2026-12-26

[Trace](ml/results/diagnostics-demo/gradients.jsonl) · [Dashboard](ml/diagnostics.html). Repeated the V4.8 short demo with the expanded probes. At 163,840 steps the saved policy and Adam state tensors matched the earlier demo exactly. Of 1,920 optimizer steps, 16 exceeded the shared 0.5 cap. The actor alone was within the cap in all 16. These shortened schedules cannot answer the late-training question. No clipping or optimization settings changed.

### V4.10–12 card scorer widths • 2026-12-26

[Tournament and seed data](ml/results/v4-scorer/README.md) · [128](ml/results/panel-scorers/card128/README.md) · [384](ml/results/panel-scorers/card384/README.md) · [512](ml/results/panel-scorers/card512/README.md) · [Tactics](ml/results/panel-scorers/tactics.md)

Seeds 55 and 56, 20M steps, strategy 96×3. Versus V3-A, widths 128/256/384/512 scored 76.98/78.78/78.64/78.27. The 512 scorer gained 0.97 percentage points of win share over 256 there. In seat-swapped direct games against 256, win share differences for 128/384/512 were −2.61/−3.88/−2.75 percentage points. The 95% intervals across 480 deals exclude zero for 384 and 512, but cover only two training seeds and multiple comparisons were made. Keep V4.8. Mean training times were about 49/56/65/73 minutes with diagnostics introduced partway through the study.

[Local traces](ml/checkpoints/v4-scorer/) for seed 56 show 93.4%, 92.2% and 92.1% of updates near the gradient limit for 128/384/512 over the last ten diagnostic windows. Pre-clip magnitudes and actor versus critic contributions remain unknown.

**Follow-up on scorer width telemetry.** Across the four [available local traces](ml/checkpoints/v4-scorer/), the fraction near the cap rose from 20–34% in the first ten sampled updates to 42–47% around 10M (rows 96–105) and 92–94% in the final ten. This describes post-clipping frequency only. The [depth study](ml/EVALUATION.md#card-scorer-depth) collects pre-clipping data.

### Overnight V4 architecture screen

December 27, 2026. Seeds 55 and 56, 20M steps each. Ten successful trainers across the first three studies, 50 exports without warnings, recorded ONNX hashes verified. Five panels each have 480 paired deals per lineup per seed and seat-swapped direct games. Intervals measure deal uncertainty, with only two training seeds and multiple comparisons.

- [Matched scorer depth](ml/results/v4-scorer-depth/README.md). Single 256 scored 78.78 versus V3-A. [140×2](ml/results/v4-scorer-depth/panel-d2/README.md) and [112×3](ml/results/v4-scorer-depth/panel-d3/README.md) scored 78.18 and 77.89, lost points across all six panel lineups and trailed direct win share by 2.76 and 4.70 pp.
- [Compact scorer](ml/results/v4-scorer-compact/README.md). 96×2 took 52.7 minutes versus 57.6 for 256. Direct win share differences were −0.79 pp [versus 256](ml/results/v4-scorer-compact/panel-vs-d1/README.md) and +0.35 pp [versus 140×2](ml/results/v4-scorer-compact/panel-vs-d2/README.md). Both intervals include zero.
- [Strategy depth](ml/results/v4-strategy-depth/README.md). 96×2 strategy averaged 54.4 minutes and 79.00 versus V3-A. It led 7♥ at all ten checkpoints but chose A♥ on the second case at both finals. [Direct](ml/results/v4-strategy-depth/panel-vs-d1/README.md) win delta −1.47 pp [−3.97, +1.04], mixed +4.38 pp [+1.29, +7.46]. Both actor and critic lost a layer. Confirm before promotion.
- [Gradient measurements and local traces](ml/results/v4-scorer-depth/gradients.md). Final V4.8 actor and critic mean norms 0.710 and 0.160. Actor alone exceeded 0.5 on 89.32% of sampled minibatches versus 93.28% jointly. Mean gradient retained 72.13%. No causal conclusion about clipping and strength.

### Full-width card scorer interim • 2026-12-27

[Seed 55](ml/results/v4-scorer-full/55.json) · [Live summary](ml/results/v4-scorer-full/README.md). At 20M, 256×256 scored 79.30 versus V4.8 at 78.64 against V3-A, with 29.67% versus 28.11% win share. Against V2 and heuristic, point differences were −0.10 and −0.07. Five export checks without warnings. One seed only, pending seed 56 and modern panels.

### Strategy confirmation and export timing

December 27, 2026. Six remaining runs exited successfully, all 30 export checks passed without warnings, recorded ONNX hashes verified and all six paired panels have 2,880 records per seed. The completed full scorer launchd job retried against protected existing paths and was removed after completion.

- [Strategy seeds 55–56](ml/results/v4-strategy-depth/README.md) and [57–58](ml/results/v4-strategy-confirm/strategy2/README.md). Two-layer strategy with single 256 scorer averaged 79.01 points, 28.92% win share and 70.97% exact against V3-A versus three layers at 78.55, 27.86%, 70.66%. Paired point differences −0.04, +0.47, +0.88, +0.54 from rounded scores. Four-seed mean gains against V2 and heuristic were 0.50 and 0.82 points. [First](ml/results/v4-strategy-depth/panel-vs-d1/README.md) and [confirmation](ml/results/v4-strategy-confirm/strategy2/panel-vs-d1/README.md) direct win differences −1.47 and +2.45 pp, both intervals include zero. Deals and third-party V4.8 opponent differ. Both actor and critic changed. The 7♥ lead appeared on 3/4 seeds at 2M and 4/4 at 20M, but only 1/4 chose the guaranteed 2♠ discard at 20M versus 3/4 for V4.8.
- [256×256](ml/results/v4-scorer-full/README.md) averaged 78.98 and 29.60% versus V3-A on 55–56, 70.9 minutes per run. [Panel](ml/results/v4-scorer-full/panel-vs-d1/README.md) positive points on five opponent lineups but direct −0.29 points and −0.47 pp win share. [Combined](ml/results/v4-strategy-confirm/combined/README.md) took 49.5 minutes, 78.38 and 28.30%, [direct against two-layer strategy with 256](ml/results/v4-strategy-confirm/combined/panel-vs-strategy2/README.md) −1.08 points [−1.86, −0.31] and −2.11 pp [−4.65, +0.43]. Intervals reflect deal sampling only.
- [Benchmark](ml/benchmark_v4_exports.py) · [Raw timings](ml/results/v4-strategy-confirm/inference.json). Mac Mini, CPU ONNX Runtime, one intra-op thread, nine randomized blocks of 1,000 calls after warmup, alternating two tactical views. Median microseconds including observation encoding and legal selection, excluding game simulation and loading. Plain 384×3 21.83, six-way average 59.96, V4.8 33.50, two-layer strategy 32.31, full scorer 39.67, combined 33.16. Strategy2 export 325,621 bytes versus plain 2,012,342. Throughput at larger batch sizes and browser latency remain unmeasured.

### Encoder screen interim • December 27 at 21:54 Central

[48](ml/results/v4-encoder-screen/e48/README.md), [48×2](ml/results/v4-encoder-screen/e48x2/README.md) and [32](ml/results/v4-encoder-screen/e32/README.md) scored 79.49, 79.54 and 80.15 against V3-A on seeds 55/56, compared with 79.00 for 64 and 79.81 for plain 384×3. The 32-wide model gained 1.80 and 0.51 over 64. Hands 7–10 contributed about 0.74 of the 1.15 mean point gain. [Paired panel](ml/results/v4-encoder-screen/e32/panel/README.md) positive points in all six lineups. Direct +1.00 points [0.29, 1.72] and −0.24 pp win share [−2.78, 2.29]. Deal intervals do not cover training seed uncertainty. [32×2](ml/results/v4-encoder-screen/e32x2/55.json) reached 80.09 on seed 55 only so far. Seven successful exits, 35 export checks without warnings and recorded ONNX hashes verified. Final seed and tactical review pending.

### Encoder confirmation interim

December 28 at 07:13 Central. [32×2](ml/results/v4-encoder-screen/e32x2/README.md) completed at 79.66 versus 80.15 for 32 against V3-A. Across both encoder studies 17 trainers finished with 85 export checks without warnings and verified ONNX hashes. Last 16×2 seed and two panels pending.

- [32 confirmation](ml/results/v4-encoder-confirm/e32/README.md) and [initial pair](ml/results/v4-encoder-screen/e32/README.md). Against V3-A across 55–58, 32 scored 79.97 versus 79.01 for 64, 79.73 for plain 384×3 and 80.97 for averaged. [Direct versus plain](ml/results/v4-encoder-confirm/e32/panel-vs-plain/README.md) at 20M on 480 fresh deals with seat swaps, +1.78 points [1.13, 2.44], +4.67 pp win share [2.62, 6.73]. Positive on both metrics in all four pairs. Intervals cover deal variation.
- On seeds 55/56, [24](ml/results/v4-encoder-confirm/e24/README.md) averaged 80.12, [16](ml/results/v4-encoder-confirm/e16/README.md) 80.48 and [24×2](ml/results/v4-encoder-confirm/e24x2/README.md) 80.24. [16 vs 32](ml/results/v4-encoder-confirm/e16/panel-vs-e32/README.md) positive point differences on all six tables. Direct +0.50 points [−0.22, 1.22], +3.67 pp win share [1.08, 6.26]. Two seeds and multiple comparisons warrant replication. [16×2 seed 55](ml/results/v4-encoder-confirm/e16x2/55.json) scored 76.76.

### Encoder confirmation complete

December 28. All ten overnight trainers exited successfully, 50 export checks had no warnings, ONNX hashes verified, eight panels and [tactical review](ml/results/v4-encoder-confirm/tactics.md) complete. [16×2](ml/results/v4-encoder-confirm/e16x2/README.md) versus [single 16](ml/results/v4-encoder-confirm/e16/README.md) against V3-A at 20M scored 76.76 vs 80.05 on seed 55 and 80.44 vs 80.90 on 56. [Direct](ml/results/v4-encoder-confirm/e16x2/panel-vs-e16/README.md) two-layer minus single was −1.20 points and −3.78 pp win share. Seed 55 contributed −2.98 points and seed 56 +0.59. The loss concentrates in one training run, so avoid inferring a general depth penalty from the pooled deal intervals. Single 16 selected the tested alternative on 27/48 legacy examples versus 21/48 for 16×2. Confirm single 16 on fresh training seeds.

### Encoder boundary interim

December 28 at 12:43 Central. Four successful exits and 20 exports without warnings. Recorded ONNX hashes verified. [16 confirmation](ml/results/v4-encoder-boundary/e16/README.md) plus [seeds 55/56](ml/results/v4-encoder-confirm/e16/README.md) gave 79.56 versus 79.97 for 32 against V3-A over four seeds. On [seed 57](ml/results/v4-encoder-boundary/e16/57.json) 16 trailed 32 by 3.26 points, including 2.77 in hands 7–10. [Direct](ml/results/v4-encoder-boundary/e16/panel-vs-e32/README.md) 16 minus 32 was −0.55 points and −1.06 pp win share. One poor run accounted for the aggregate deficit. Retain it in the estimate.

[12 on 55/56](ml/results/v4-encoder-boundary/e12/README.md) scored 80.44 with 31.88% win share against V3-A, led 7♥ at all ten checkpoints and chose 2♠ at both finals. [Direct versus 16](ml/results/v4-encoder-boundary/e12/panel-vs-e16/README.md) +0.23 points [−0.49, +0.95] and +0.86 pp [−1.72, +3.44]. Neither establishes superiority. Both 8-wide runs still pending final evaluation.

### Encoder boundary complete

December 28. Six trainers exited successfully, 30 export checks without warnings, ONNX hashes verified, all three panels and [tactics](ml/results/v4-encoder-boundary/tactics.md) complete. [8-wide results](ml/results/v4-encoder-boundary/e8/README.md) on 55/56 scored 80.86 and 80.15 against V3-A. Mean 80.50 versus 80.44 for 12 and 80.48 for 16. Training averaged 48.4 minutes. [Direct versus 16](ml/results/v4-encoder-boundary/e8/panel-vs-e16/README.md) +0.12 points [−0.65, +0.89] and −0.89 pp win share [−3.53, +1.76]. Both 8-wide seeds selected 7♥ and 2♠ at 20M. No clear separation on two seeds, and the earlier 16 confirmation cautions against selecting on this pair alone.

### Suit encoder inference timing • December 28

[Benchmark](ml/benchmark_encoder_width.py) · [Raw timings](ml/results/encoder-inference-20261228.json). Mac Mini before training, CPU ONNX Runtime, one intra-op thread, seed 55 at 20M, two alternating tactical positions. Median of nine shuffled blocks after warmup. Full choices including encoding and masking at widths 64/32/16/12/8 took 32.83/32.45/32.21/32.09/32.12 µs versus plain 384×3 at 21.77. Forward only at batch 256 took 2.730/2.617/2.577/2.518/2.505 µs per position versus plain 1.175. Narrowing helps modestly in batches. Tiny single-move gaps may be noise. Browser and full search speed remain unmeasured.

### Final encoder confirmation • December 28

[Four-seed summary and raw reports](ml/results/v4-encoder-final/README.md) · [Controller](ml/train_encoder_final.py). Four successful trainers, 20 exports without parity warnings, ONNX hashes verified, five complete four-seed panels and tactical review. At 20M against V3-A, 8 scored 80.49 versus 80.24 for 12 and 79.73 for original. Width 12 led both 16 and 32 on mean points and win share across all six modern tables. Direct 12 minus 8 was +0.27 points [−0.25, +0.80] and +0.78 pp win share [−1.12, +2.68]. Intervals cover deal variation only. Recommend starting PPO experiments with 12, retaining 8 as a close alternative.

### PPO learning rate after 10M

December 29, 2026. [Schedule protocol](ml/EVALUATION.md#v4-learning-rate-after-10m) · [Four-seed tournaments](ml/results/v4-lr-tail/README.md) · [Midpoint verification](ml/results/v4-lr-tail/midpoint-checks.json) · [Tactics](ml/results/v4-lr-tail/tactics.md). All 12 jobs exited successfully, policy and Adam tensors matched the linear controls at 10M and 60 export checks passed without warnings. Verified ONNX hashes and 34,560 panel records. Every schedule chose 7♥ on all four final seeds and 2♠ on three.

| Schedule | Points vs V3-A | Win share | Exact bids | Direct Δ points vs linear (95% interval) | Actor movement | PPO clip fraction |
|---|---:|---:|---:|---:|---:|---:|
| Linear | 80.24 | 31.27% | 72.02% | Reference | 0.001958 | 0.88% |
| [Moderate](ml/results/v4-lr-tail/panel-moderate/README.md) | 80.09 | 30.72% | 71.88% | −0.51 [−1.00, −0.02] | 0.005194 | 2.58% |
| [Hold](ml/results/v4-lr-tail/panel-hold/README.md) | 80.10 | 30.48% | 71.83% | −1.02 [−1.56, −0.48] | 0.008259 | 3.90% |
| [Accelerated](ml/results/v4-lr-tail/panel-accelerated/README.md) | 80.39 | 31.40% | 72.14% | −0.20 [−0.67, +0.27] | 0.001632 | 0.68% |

Actor movement is the mean Adam update norm over the last ten sampled PPO updates per seed. [Local traces](ml/checkpoints/v4-lr-tail/) use [earlier](ml/checkpoints/v4-encoder-boundary/e12/) and [later](ml/checkpoints/v4-encoder-final/e12/) e12 controls. Holding the rate at 0.000165 produced 4.2 times the weight movement of linear and lost points on all six panel lineups. Accelerated edged linear on historical V3-A deals but trailed by 0.19 points on fresh V3-A deals. Direct intervals cover deal uncertainty across 480 deals, conditional on four seeds, without multiple-comparison correction. Retain linear at 20M. Longer horizons remain open.

## PPO initial learning rate

December 29, 2026. [Runner](ml/train_lr_start.py) · [Four seed reports and probes](ml/results/v4-lr-start/README.md) · [Rate checks](ml/results/v4-lr-start/rate-checks.json) · [Tactics](ml/results/v4-lr-start/tactics.md). Fixed V4 with 12-wide suit encoder, seeds 55–58, 20M steps. Reused the original controls. All eight new runs exited successfully. All 101 sampled rates per run from 10M onward matched the controls exactly. Verified 40 ONNX exports and hashes and 23,040 panel records.

| Start | Points vs V3-A | Win share | Exact bids | Direct Δ points vs original (95% interval) | Early actor update norm | Early PPO clip fraction |
|---|---:|---:|---:|---:|---:|---:|
| [0.00020](ml/results/v4-lr-start/panel-lower/README.md) | 79.45 | 30.16% | 71.42% | −1.32 [−1.87, −0.77] | 0.00876 | 3.51% |
| 0.00030 | 80.24 | 31.27% | 72.02% | Reference | 0.01123 | 4.52% |
| [0.00045](ml/results/v4-lr-start/panel-higher/README.md) | 80.07 | 30.74% | 71.96% | −0.67 [−1.22, −0.12] | 0.01502 | 5.92% |

Diagnostics average 400 samples per setting before 10M from local model.diagnostics.jsonl traces. At 2M the higher rate chose 7♥ on 4/4 seeds, original 3/4 and lower 0/4. All reached 4/4 at 20M. Both alternatives trailed on points across all six fresh lineups, with most direct losses in hands 7–10. Direct intervals cover 480 deals conditional on four seeds, without multiple-comparison correction. Keep the original linear schedule at 20M. The best schedule for longer runs remains open.

## PPO epochs

December 30, 2026. [Runner](ml/train_epochs.py) · [Four seed reports](ml/results/v4-epochs/README.md) · [Schedules and timings](ml/results/v4-epochs/epoch-checks.json) · [Tactics](ml/results/v4-epochs/tactics.md). Compared 20M steps across seeds 55–58 with saved six-epoch controls labeled linear. Verified all 12 successful exits, matched learning rate and entropy schedules, 60 export checks and hashes, 34,560 panel records and 16 tactical model hashes.

| Epochs | Minutes | Points vs V3-A | Win share | Exact bids | Direct Δ points vs six (95% interval) | PPO clip fraction | Approx. KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| [2](ml/results/v4-epochs/panel-epochs2/README.md) | 35.5 | 71.02 | 16.72% | 65.05% | −10.03 [−10.88, −9.17] | 1.07% | 0.00143 |
| [4](ml/results/v4-epochs/panel-epochs4/README.md) | 43.1 | 77.36 | 26.17% | 70.00% | −3.55 [−4.18, −2.92] | 2.34% | 0.00296 |
| 6 | 48.9 | 80.24 | 31.27% | 72.02% | Reference | 3.45% | 0.00417 |
| [8](ml/results/v4-epochs/panel-epochs8/README.md) | 57.6 | 79.54 | 29.77% | 71.59% | −1.42 [−1.94, −0.90] | 4.58% | 0.00556 |

Minutes average the last diagnostic elapsed time per seed. Controls ran earlier, so machine load may differ. PPO metrics average 201 sampled updates per seed. Policy movement rose with epoch count. Six led on points across all six fresh lineups. Hands 7–10 accounted for 2.41 of the 3.55 points lost by four epochs in direct play. All 16 models chose 7♥ at 20M. Four epochs chose 2♠ on all four seeds versus three for six, illustrating the limits of individual probes. Direct intervals cover 480 deals conditional on four training seeds without multiple-comparison correction. Retain six at 20M. Whether more fresh experience compensates for fewer epochs at equal elapsed time remains untested.

## Late entropy taper

December 30, 2026. [Runner](ml/train_entropy_taper.py) · [Four seed reports](ml/results/v4-entropy-taper/README.md) · [Schedule and state checks](ml/results/v4-entropy-taper/taper-checks.json) · [Paired panel and raw records](ml/results/v4-entropy-taper/panel-taper/README.md) · [Tactics](ml/results/v4-entropy-taper/tactics.md). All four six-epoch runs exited successfully. Policy and Adam state matched the saved controls at 10M for seeds 55–58. Verified 201 schedule samples per run, 20 exports and hashes, 11,520 panel records and eight tactical model hashes.

| Entropy coefficient after 10M | Points vs V3-A | Win share | Exact bids | Direct points | Direct win share | Direct exact bids |
|---|---:|---:|---:|---:|---:|---:|
| Hold 0.005 | 80.24 | 31.27% | 72.02% | 77.46 | 26.64% | 69.58% |
| Linear to zero by 20M | 80.70 | 31.54% | 72.32% | 77.28 | 25.77% | 69.33% |

On fresh deals the taper gained points and win share on all five outside lineups. Equal-weight mean point gains per seed were +0.35, +0.83, +0.19 and +0.08. Only V4.8 had a point interval excluding zero (+0.71, 95% interval +0.12 to +1.30). Direct play averaged −0.18 [−0.67, +0.32]. Panel intervals cover 480 deals conditional on four seeds without adjustment for multiple comparisons. The historical V3-A gain of +0.46 had a four-seed interval of −0.12 to +1.04.

[Last ten sampled updates per seed](ml/results/v4-entropy-taper/last-ten-diagnostics.json) excluding forced choices showed mean top card probability rising from 85.43% to 86.09% and top bid probability from 95.91% to 96.06%. These are on-policy samples from different positions. PPO clipping was 0.88% for both. Both schedules chose 7♥ on all four final seeds and 2♠ on three. Tested alternatives on the 24 legacy examples rose from 46 to 53 of 96 decisions. These selected cases do not establish general strength. Keep the baseline pending independent confirmation.

## Entropy confirmation

December 30, 2026. [Runner](ml/train_entropy_confirm.py) · [Seed reports](ml/results/v4-entropy-confirm/README.md) · [Checks](ml/results/v4-entropy-confirm/pair-checks.json) · [Primary result](ml/results/v4-entropy-confirm/primary.json) · [Panel and raw deals](ml/results/v4-entropy-confirm/panel/README.md). All eight 20M runs exited successfully. Verified identical policy and Adam state at 10M in each pair, 201 schedule samples per pair, 40 exports and hashes, 46,080 paired panel records and eight tactical model hashes.

| Setting after 10M | Outside points | Win share | Exact bids | Direct points | Direct win share | Direct exact bids |
|---|---:|---:|---:|---:|---:|---:|
| Hold 0.005 | 77.04 | 26.57% | 69.32% | 75.78 | 24.47% | 68.28% |
| Taper to zero | 76.74 | 25.54% | 69.09% | 75.80 | 24.27% | 68.31% |

The prespecified equal-weight mean over five outside lineups reversed from +0.36 in the first screen to −0.30 points. Differences for seeds 71–74 were −0.33, −0.21, −0.59 and −0.06. The approximate 95% interval across 1,920 fresh deals was [−0.46, −0.14] with seeds fixed and repeated observations grouped by deal. The paired t interval over four training seeds with deals fixed was [−0.66, +0.06]. Neither interval captures both sources of uncertainty. Direct play was +0.02 [−0.22, +0.26] by deal.

[Last ten diagnostic samples per seed](ml/results/v4-entropy-confirm/last-ten-diagnostics.json) show mean top probability on non-forced choices rising from 85.71% to 86.33% for cards and 96.08% to 96.20% for bids. Positions can differ across policies. PPO clip fraction was 0.93% versus 0.89%. The taper selected the [legacy alternatives](ml/results/v4-entropy-confirm/tactics.md) 53 times versus 54 of 96 for hold. Retain 0.005 at this budget. Increased confidence replicated, while evidence of better play did not.

## PPO minibatches

December 31, 2026. [Runner](ml/train_minibatch.py) · [Seed reports](ml/results/v4-minibatch/README.md) · [Checks](ml/results/v4-minibatch/batch-checks.json) · [Diagnostics and outside comparisons](ml/results/v4-minibatch/diagnostic-summary.json) · [Tactics](ml/results/v4-minibatch/tactics.md). All eight 20M runs exited successfully. Seeds 55–58 matched the saved 512 controls on learning rate, entropy coefficient and sampled steps. Verified update counts, 40 export checks and hashes, 23,040 paired records and 12 tactical model hashes.

| Batch | Updates per rollout | Minutes | Points vs V3-A | Win share | Exact bids | PPO clip fraction | Approx. KL | Gradients over limit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [256](ml/results/v4-minibatch/panel-batch256/README.md) | 192 | 51.9 | 80.70 | 32.17% | 72.34% | 4.87% | 0.00624 | 87.1% |
| 512 | 96 | 48.9 | 80.24 | 31.27% | 72.02% | 3.45% | 0.00417 | 52.7% |
| [1,024](ml/results/v4-minibatch/panel-batch1024/README.md) | 48 | 50.8 | 78.14 | 27.52% | 70.50% | 2.34% | 0.00296 | 12.5% |

All models reviewed 8,192 transitions six times per rollout. Diagnostics average 201 sampled updates per seed. Minutes use the last elapsed diagnostic time. The controls ran earlier, so load differences may affect timings.

Against five equally weighted outside lineups, 256 gained 0.09 points [−0.28, +0.45] and split the seeds two apiece. Direct play was +0.05 [−0.50, +0.60] with identical 24.78% win share. The 1,024 setting lost 2.11 points [−2.52, −1.71] outside and 2.28 [1.73, 2.83] directly. Approximate 95% intervals group repeated observations by deal over 480 deals with four fixed seeds. All 12 models played 7♥ at 20M. Both variants chose 2♠ on four seeds versus three for 512.

Keep 512 at six epochs. Smaller batches changed both gradient noise and update count. The high frequency of gradient clipping alone does not establish harm. Four epochs at 256 could test whether more updates compensate for fewer passes.

## Epoch and minibatch interaction

December 31, 2026. [Runner](ml/train_batch_interaction.py) · [Seed reports](ml/results/v4-batch-interaction/README.md) · [Checks](ml/results/v4-batch-interaction/update-checks.json) · [Contrasts](ml/results/v4-batch-interaction/contrast.json) · [Diagnostics](ml/results/v4-batch-interaction/diagnostics.json) · [Tactics](ml/results/v4-batch-interaction/tactics.md). Four successful 20M runs, seeds 55–58. Verified 128 updates per rollout and matched schedules over 201 samples per run, 20 exports and hashes, 69,120 paired records and 16 tactical model hashes.

Five outside lineups weighted equally on the same 960 fresh deals. Times use the final diagnostic sample and may reflect differing machine loads across studies.

| Epochs | Batch | Minutes | Points | Win share | Exact bids | PPO clip fraction | Approx. KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 512 | 43.1 | 74.58 | 22.39% | 67.63% | 2.34% | 0.00296 |
| 4 | 256 | 44.4 | 77.30 | 26.53% | 69.60% | 3.36% | 0.00405 |
| 6 | 512 | 48.9 | 77.84 | 27.73% | 69.97% | 3.45% | 0.00417 |
| 6 | 256 | 51.9 | 77.81 | 27.52% | 69.90% | 4.87% | 0.00624 |

Halving the batch raised points by 2.73 at [four epochs](ml/results/v4-batch-interaction/four/README.md) and changed points by −0.03 at [six](ml/results/v4-batch-interaction/six/README.md). The difference was +2.75, positive on all four seeds. The approximate 95% interval across deals with seeds fixed was [+2.33, +3.17], versus [−1.37, +6.88] across four seeds with deals fixed. Neither captures both sources of variation.

[Four at 256 versus six at 512](ml/results/v4-batch-interaction/baseline/README.md) saved 4.49 minutes per run (9.2%) but lost 0.53 points outside [−0.79, −0.27] and 0.76 directly [−1.14, −0.38] across deals. Outside differences by seed were +0.15, −3.23, +0.50 and +0.45. The four-seed interval was [−3.40, +2.34]. PPO clipping and policy movement approached baseline despite more frequent gradient clipping (87.8% versus 52.7%). This does not isolate a causal mechanism. Keep six at 512 for the next study.

## GAE lambda and gradient clipping

January 1, 2027 · [Lambda checks](ml/results/v4-gae/gae-checks.json) · [Cap checks](ml/results/v4-grad-cap/cap-checks.json) · [Lambda seed reports](ml/results/v4-gae/README.md) · [Cap seed reports](ml/results/v4-grad-cap/README.md)

Twelve 20M runs on seeds 55–58 varied one setting from the saved V4 controls (lambda 0.95, cap 0.5). All exited successfully. All 201 samples per run matched step, learning rate and entropy schedules with 96 optimizer steps per rollout. All 60 exports passed without warnings, maximum discrepancy 0.00000954.

Mean paired changes against five outside lineups, 480 deals per lineup per seed. Lambda used deals starting at 1,470,000 and cap at 1,480,000. Direct seat swaps are separate. Brackets give approximate 95% t intervals over four training seeds conditional on the deals. Win share splits ties. Exact and win changes are percentage points. Long hands sum points on rounds 7–10.

| Change and raw panel | Points [95%] | Win | Exact | Long hands | Direct points | Direct win | Direct exact |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Lambda 0.90](ml/results/v4-gae/panel-gae90/) | −0.49 [−4.45, +3.46] | −0.58 | −0.38 | −0.59 | −0.48 | −1.98 | −0.35 |
| [Lambda 1.00](ml/results/v4-gae/panel-gae100/) | −0.99 [−1.51, −0.47] | −1.84 | −0.82 | −0.61 | −0.90 | −2.02 | −0.76 |
| [Cap 1.0](ml/results/v4-grad-cap/panel-cap1/) | −0.82 [−3.57, +1.92] | −1.46 | −0.56 | −0.78 | −0.77 | −2.05 | −0.52 |

Outside point changes by seed 55–58 were +1.04, −4.21, +0.60, +0.59 for lambda 0.90, −1.41, −1.08, −0.68, −0.80 for 1.00 and −0.27, −3.36, −0.15, +0.49 for cap 1.0. Exact bids depend on both bidding and play.

Last ten sampled windows per seed from local model.diagnostics.jsonl traces. Minutes are mean training time across entire runs. The saved controls ran earlier so timing differences may reflect machine load.

| Setting | Minutes | Explained variance | Value loss | Clipped | Mean gradient multiplier | Mean actor update norm |
|---|---:|---:|---:|---:|---:|---:|
| Control | 48.94 | 0.378 | 0.158 | 82.73% | 0.836 | 0.001958 |
| Lambda 0.90 | 53.17 | 0.449 | 0.124 | 72.92% | 0.859 | 0.001950 |
| Lambda 1.00 | 52.28 | 0.313 | 0.208 | 90.89% | 0.790 | 0.001933 |
| Cap 1.0 | 50.99 | 0.391 | 0.155 | 0.96% | 0.999 | 0.001949 |

Lambda changes the critic target itself, so lower loss alone cannot establish better final score prediction. The higher cap barely changed mean actor step magnitude. Update directions may still differ. Across 24 selected older examples per seed the tested alternative was chosen 46/96 times for control, 48 for lambda 0.90, 46 for 1.00 and 55 for cap 1.0. Both [lambda](ml/results/v4-gae/tactics.md) and [cap](ml/results/v4-grad-cap/tactics.md) reviews also cover eight newer cases. These selected cases cannot estimate general strength.

Retain both defaults. Inspect seed 56 across milestones before considering fresh paired seeds for 0.90. A shared failure mechanism remains speculative.

## Seed 56 bidding

January 1, 2027 · [Method and swaps](ml/results/v4-seed56/README.md) · [Opening decisions](ml/results/v4-seed56/bids.json) · [All checkpoints](ml/results/v4-seed56/summary.json)

On 2,000 identical ten-card opening hands, both seed 56 variants chose three zero times at 2M, 5M, 10M, 15M and 20M. Control chose three 873 times at 2M and 991 at 20M. At 20M all nine corresponding models from seeds 55, 57 and 58 chose three 901–1,020 times. None of the twelve final policies chose four or higher. The observed ceiling was present before a consistent score gap emerged. At 2M lambda 0.90 actually led the control by 1.46 points on 240 deals.

On [960 new matches per combination](ml/results/v4-seed56/56-20.json) against V4.8, seed 56 lost 4.32 and 4.16 points respectively for lambda 0.90 and cap 1.0. Hands 7–10 accounted for 3.99 and 3.43 points. Holding each card player fixed and switching to the control bidder gained 3.69 ± 0.81 and 3.41 ± 0.76 points (approximate 95% paired deal intervals). Rounds where the control bid three contributed 3.31 and 3.07 points. Conversely the experimental bidders cost the control player 4.74 and 4.64 points. Training confidence on ten-card bids was already high at 2M (97.3%, 96.4% versus 92.6% mean favorite probability over ten diagnostic windows).

The losses follow the bidder on this lineup. The original cause and recurrence rate remain unknown. Keep both defaults and retain the outlier in study averages. Test whether larger legal bids improve expected points before prescribing exploration changes.

## High bids on strong hands

January 1, 2027 · [Methods and raw results](ml/results/v4-high-bids/README.md) · [Estimates](ml/results/v4-high-bids/summary.json) · [Match pairs](ml/results/v4-high-bids/matches.jsonl)

None of 60,000 fresh V4 control opening bids at 8–10 cards exceeded three. A rule selected on a separate 540-hand screen counted trumps and off-suit aces, bidding four at five counted cards and five at six or more. On 4,555 qualifying openings, mean score rose 2.15 ± 0.27 points against V4.8 and 1.99 ± 0.27 against Plain 60M. On 8,000 additional V4.8 matches across all bidding positions the rule affected 1,745 and improved overall points by 0.59 ± 0.10, win share by 0.79 ± 0.40 percentage points and exact bids by 0.33 ± 0.07 percentage points. Intervals are approximate 95% over deals with fixed models. All four control seeds gained points.

The tested V4 policies can play effectively for larger bids once given the target. How they learned the observed ceiling remains open. Keep the override as an evaluation reference and test whether training can recover the opportunity without hard-coded decisions.

## Legacy opening bids

January 1, 2027 · [Evaluator](ml/evaluate_legacy_bids.py) · [Counts](ml/results/legacy-opening-bids.json) · [Paired outcomes](ml/results/legacy-bid-five.json)

Replayed the same 60,000 first-to-bid deals used for V4, 20,000 each at 8–10 cards. Both frozen 384×3 seeds (63 and 64) saw every deal at each checkpoint. All greedy bids were ≤4. V4 controls had no bids above three. The fraction bidding four averaged across the two legacy seeds was as follows.

| Model | 8 cards | 9 cards | 10 cards |
|---|---:|---:|---:|
| Plain 20M | 7.52% | 11.98% | 17.37% |
| Averaged 20M | 7.43% | 11.87% | 17.19% |
| Plain 60M | 8.86% | 13.72% | 19.46% |
| Averaged 60M | 8.79% | 13.55% | 19.26% |

On the 873 deals with at least six trumps plus off-suit aces, replaying the plain model against three V4.8 opponents with bid five instead of its own choice gained 1.75 ± 0.53 points at 20M and 1.80 ± 0.52 at 60M. At 60M exact rates rose from 50.1% to 58.8%. Approximate 95% paired intervals average both models on each deal before measuring variation. Rows store deal seed, original bid, original tricks and forced-five tricks. Both runs gained at both checkpoints. This is a selected subset of opening hands with a single opponent lineup. Different training seeds and settings limit architectural attribution.

## Shared bids across architectures

January 1, 2027 · [Results and protocol](ml/results/shared-bids/README.md) · [Raw games](ml/results/shared-bids/games.jsonl) · [Bid traces](ml/results/shared-bids/bid-traces.json)

With identical bids on 3,200 fresh matches against V4.8, compact V4 20M gained 2.32 ± 0.52 points and 4.25 ± 1.69 percentage points of win share over plain 384×3 20M. All four seed comparisons were positive. Against plain 60M the gains were 0.54 ± 0.50 and 2.41 ± 1.69 percentage points. With native bids the corresponding point gaps were +2.08 and −0.32. Uncertainty is approximate 95% over paired deals conditional on these models. Changing bidders can help or hurt either player. This test is limited to one opponent lineup.

On 2,000 ten-card openings at 2M, all four plain 384×3 seeds chose four sometimes, two of four wide V4 seeds did, and none of four compact V4 seeds did. Those patterns persisted through 20M. Compact V4 had higher mean favorite probability at 2M (94.2% versus 86.0% for plain V3). Early loss of exploration is plausible. Neither its cause nor the effect of individual modules is established.

## Early bidding entropy

January 1, 2027 · [Checks](ml/results/v4-bid-early/bid-checks.json) · [Seed reports](ml/results/v4-bid-early/README.md) · [0.04 panel](ml/results/v4-bid-early/panel-bid04/) · [0.08 panel](ml/results/v4-bid-early/panel-bid08/) · [Tactics](ml/results/v4-bid-early/tactics.md)

All four 20M jobs on seeds 55 and 56 exited successfully. Verified 20 exports, 201 samples per trace, matched play schedules and 96 updates per rollout. Bidding alone started at 0.04 or 0.08 versus 0.02 and decayed to 0.005 at 10M. Deltas below average both saved control pairs on the same 480 deals per lineup. Approximate 95% half-widths cluster by deal after averaging seeds and lineups. They exclude training uncertainty. Direct games swap seats. Long points cover hands 7–10.

| Start | Lineups | Points | Win share (pp) | Exact (pp) | Long points |
|---|---|---:|---:|---:|---:|
| 0.04 | Five outside | −0.16 ± 0.51 | +0.69 ± 1.43 | −0.18 ± 0.44 | −0.18 |
| 0.08 | Five outside | +0.10 ± 0.54 | +0.93 ± 1.52 | +0.10 ± 0.45 | +0.30 |
| 0.04 | Direct | +0.07 ± 0.70 | −1.13 ± 2.59 | +0.04 ± 0.59 | −0.10 |
| 0.08 | Direct | +1.31 ± 0.74 | +2.28 ± 2.81 | +1.13 ± 0.62 | +1.15 |

Only 0.08 seed 55 preferred four in sampled ten-card windows. From 1–3M it sampled four 311 times and preferred it 271 times in 2,524 decisions. After 10M those figures were 2,337 and 2,295 in 12,819. The other three sampled four just three times combined after 1M. Five appeared in samples but never as the ten-card favorite. Local traces are in ml/checkpoints/v4-bid-early. In [final panel counts](ml/results/v4-bid-early/panel-bid08/0.json), seed 55 made 868/1,487 fours including 378/616 on ten cards. Counts include both direct seats. No final candidate or control chose five. Outside point changes for 0.08 were +0.28 and −0.08, direct +0.98 and +1.65. The direct gain cannot be attributed solely to bidding four. Keep the control pending longer taper results and fresh seeds.

## Longer bidding entropy

January 2, 2027 · [Checks](ml/results/v4-bid-long/bid-checks.json) · [Seed reports](ml/results/v4-bid-long/README.md) · [0.02](ml/results/v4-bid-long/panel-bid02/) · [0.04](ml/results/v4-bid-long/panel-bid04/) · [0.08](ml/results/v4-bid-long/panel-bid08/) · [Tactics](ml/results/v4-bid-long/tactics.md)

All six 20M runs exited successfully. Verified 30 exports, schedules, bid counts and 96 updates per rollout. Only bidding entropy tapered over 20M steps. Compare with saved controls starting at 0.02 and reaching 0.005 by 10M. The same 480 deals per lineup were used for both studies. Intervals are approximate 95% half-widths over deals after averaging two seeds and five outside lineups. They exclude training uncertainty.

| Start | Outside points | Win share (pp) | Exact (pp) | Points 7–10 | Direct points | Direct win (pp) |
|---|---:|---:|---:|---:|---:|---:|
| 0.02 | −0.77 ± 0.50 | −0.14 | −0.54 | −0.39 | +0.32 | +0.92 |
| 0.04 | −0.56 ± 0.52 | −0.80 | −0.38 | −0.44 | +0.05 | −1.18 |
| 0.08 | +0.35 ± 0.52 | +1.23 | +0.13 | +0.42 | +0.84 | −0.65 |

For 0.08, outside point gains were +0.25 and +0.44 by seed. Win share and exact bid deltas had half-widths of 1.47 and 0.44 pp. Direct points gained 0.84 ± 0.73 with +0.59 pp exact and +0.78 long points. Comparing the longer taper directly against the early taper on outside deals gave −0.40 ± 0.50 points for 0.04 and +0.25 ± 0.53 for 0.08. Direct point margins against control fell from +1.31 to +0.84 at 0.08. No clear duration benefit.

Only 0.08 seed 55 chose four in the final panels, making 934 of 1,592 (404/668 on ten cards, including seat swaps). No five or higher appeared. In sampled ten-card decisions from 1–3M it tried four 81 times and preferred it 67 times out of 2,514. After 10M those counts were 2,397 and 2,402 out of 12,789. Seed 56 sampled four twice after 10M and never preferred it. Across the six longer runs, five appeared in sampled ten-card actions but never as the favorite. Local traces live under ml/checkpoints/v4-bid-long. The same seed succeeded under both tapers, so this is not independent replication. Retain the baseline and test a dedicated bidding layer with early 0.02 and 0.08 schedules next.
