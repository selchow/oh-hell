# Oh Hell RL • project memory

Updated 2026-12-15. This is a curated handoff from the cloud conversation. Append new findings below and keep the current state accurate.

[Research roadmap](RESEARCH_ROADMAP.md) · [Experiment summaries](EXPERIMENT_LOG.md)

## Current state

The matched entropy and V3-B count experiments are complete. V3-B showed no clear strength gain. The architecture study is complete. Depth looks promising, especially on the 7♥ lead. A fresh 2–5 layer sweep is running. Review the 3 vs 2 replication first, then deeper alternatives and cost. Test varied hands before promotion. Annealing is promising but inconclusive across seeds. The local 50M and 60M checkpoints lead on match points with very similar results. V3-A 20M remains the published benchmark. V2 remains the frozen baseline. The mobile-first web app uses V3-A 20M by default. The new model uses 12 extra inputs for known opponent voids. The original 2M phase swap found a bidding advantage against V2 only. Longer training substantially improved card play. See the experiment log below. The patch was applied locally to clean base beba9c43ecdb6008e420ed9a5d0c9035221784da. The separate cloud 200k ONNX model reproduced all five recorded scenario choices locally. Use v3a-20m for the frozen 20M benchmark and v3a-20m-blind for its masked control. The v3a alias remains the original 2M model.

## Web app

The main web entry uses the fanned hand, on-device Coach, local resume and recent scores. Player count and rules are fixed. Keep hints labeled as model preferences. Defer game review and bid success estimates until hidden-hand simulation is available.

## How we work

The project owner is an experienced frontend developer and Oh Hell player learning neural networks and RL. They call the assistant Astra. Explain why choices work, connect the math to concrete hands and distinguish hypotheses from measured results. Treat human strategy as a source of experiments. Give the owner room to discuss design choices. The priorities are learning, a genuinely strong player and an eventual shareable game with Coach Mode. Frontend polish can wait. Preserve model generations for comparisons, training opponents and eventual selectable difficulty levels.

## Where to look

- RULES.md defines the game. Four players, 10 through 1 ladder, no dealer hook, must follow suit and break trump, exact bids score 10 + bid. Misses earn zero.
- ml/oh_hell/engine.py records public trick histories. encoding.py creates the acting player's observation, env.py handles a single round, policies.py handles self-play snapshots and train.py runs MaskablePPO. The reward is round points divided by ten at the end. Checkpoints are selected by mean score against heuristic opponents.
- ml/EVALUATION.md contains commands and assumptions. ml/results/README.md explains V2 results. ml/scenarios.json holds the actual test hands. The evaluator gives agents a detached public view and only their own hand. Its current scope is round-local decisions without match standings.
- web/src/game/encoding.ts mirrors Python for V2 (463), V3-A (475) and V3-B (579). web/src/ai/onnxBot.ts reads the model input width. The V2 ONNX file stays at web/public/models/oh_hell_v2.onnx. The 200k model is for reference only.

## Why this experiment

V2 is a feedforward policy. Its 463 numbers include player-relative seats, trump-first suit rotation, own hand, flip, previous cards as a set, seat-specific current plays, bids, trick counts and engineered features. It loses who played which card after each trick. Its 63 logits represent 52 cards and 11 bids. Coach Mode displays rounded legal-action preferences. These do not estimate the chance of making a bid.

V3-A appends three opponents × four suits, clockwise starting on the left, trump first. Failure to follow suit proves a void for the round. Zero means unknown. Use completed and current public tricks, exclude self, never peek at hands. Everything else is held as close to V2 as possible. No change to reward or entropy. Keep four players for controlled comparisons. Other player counts are deferred.

## Evidence to preserve

- V2 averaged 65.68 points and 42.10% win share against three heuristic players, versus 55.13 points for the heuristic in the same spot. Against three V2 players it earned 66.11 and 24.60%. Ties split credit. Each row used 1,000 paired matches. In self-play V2 took too many tricks 25.71% of rounds and too few 14.00%. Bidding and playing could both contribute.
- The first bidder also leads in the one-card round. With win probability p, compare 11p with 10(1-p). V2 maximized expected points in 2,536 of 2,652 possible hand and flip pairs.
- The player's insight was to shed a middle trump after making their bid. In a reconstruction, having won with 8♥, V2 gave 7♥ only 0.00024% policy weight. Leading it succeeded 65.85% versus 50.15% for 3♣ over 2,000 sampled deals with V2 continuing. Sampling enforces legality, without weighting earlier choices by likelihood. This supports a hypothesis, not a universal rule.
- In the ace-and-two puzzle, discarding 2♠ guarantees making one with A♥ next trick. V2 preferred trumping immediately, succeeding in 87.1% of samples. The early V3-A checkpoint chose the safe discard but still preferred a low non-trump in the seven puzzle. Neither position shows an opponent void. Changes there cannot be directly attributed to an active flag.
- The cloud 200k checkpoint averaged 5.85 points per round against heuristic bots during training. This is not a full tournament result. Keep cloud artifacts separate.

## Local reproduction

These commands describe the completed run. Use new checkpoint, export and result paths for future runs and register new model names in evaluate.py. Run from ml/.

```sh
uv sync --extra train --extra dev
.venv/bin/python -m pytest -q
.venv/bin/python train.py --include-voids --save-path checkpoints/oh_hell_v3a.zip
.venv/bin/python export_onnx.py --checkpoint checkpoints/oh_hell_v3a_best.zip --output ../web/public/models/oh_hell_v3a.onnx
.venv/bin/python evaluate.py tournament --agents v3a v2 v3a-blind --output results/v3a.json
.venv/bin/python evaluate.py scenarios --agents v3a --samples 2000 --seed 800000 --output results/v3a-scenarios.json
```

Default target 2M steps, seed 42, eight environments, two hidden layers of 384, entropy coefficient 0.005. PPO collects full batches. V3-A is the reference, so a negative paired difference favors V3-A. The blind control masks the same model's flags at inference. This measures reliance on flags. Training effects require multiple matched seeds. Keep separate unseen deals for final evaluation.

## Open questions

See the roadmap for priorities. Revisit training schedules and richer public history after choosing an architecture. Explore simulations for decisions, targeted training and later search-guided learning. Avoid hardcoding reward bonuses for a favorite move. Sequence models and variable player counts are future experiments. Coach Mode could eventually show simulated outcomes alongside policy weights.

## Experiment log

For each meaningful run record date, question, version, seed, budget, changed variables, checkpoint, opponent lineup, paired estimates with intervals, puzzle outcomes, uncertainties and next decision. Link to raw results. Keep this document concise and never put private machine details or credentials here.

### V3-A local run • 2026-12-13

Before tournament results, selected seeds 910000–910999 for a fresh paired check alongside development seeds 410000–410999. Compare V3-A, V2 and V3-A with flags hidden against three heuristics and three V2s. Select the checkpoint by the existing 500-round heuristic score only.

[Training log](ml/results/v3a-training.log) • Fresh seed 42 with defaults above, adding only the 12 void inputs to the intended V2 setup. Training took 625.4s. Best checkpoint at 2M scored 6.61 against heuristics, saved as ml/checkpoints/oh_hell_v3a_best.zip and exported to web/public/models/oh_hell_v3a.onnx. The final full batch reached 2,007,040 steps in oh_hell_v3a.zip. Keep both local checkpoints.

Paired match points below are V3-A minus comparison, reversing the raw JSON sign. Approximate 95% intervals cover deal variation only. Each row uses 1,000 matches per candidate.

| Deals | Three opponents | vs V2 | vs blind |
|---|---|---|---|
| [Development](ml/results/v3a.json) | heuristic | −0.66 [−1.82, +0.50] | +0.04 [−0.35, +0.43] |
| Development | V2 | +0.82 [−0.28, +1.91] | −0.05 [−0.49, +0.40] |
| [Fresh](ml/results/v3a-fresh.json) | heuristic | −0.73 [−1.85, +0.38] | −0.53 [−0.95, −0.10] |
| Fresh | V2 | +0.46 [−0.66, +1.58] | −0.12 [−0.53, +0.30] |

[Masking flags](ml/results/v3a-choices.json) changed 3,339 of 40,785 development plays with a known void and multiple legal cards. No consistent benefit. Fresh against V2, bids rose from 1.20 to 1.28, too many tricks fell from 25.40% to 23.46% and too few rose from 13.62% to 15.59%. Blind bids were identical. One training seed cannot isolate training effects.

[Scenarios](ml/results/v3a-scenarios.json) • 2,000 samples, seed 800000, V3-A continuing. Chose A♥ (87.1%) over guaranteed 2♠ and 3♣ (47.50%) over 7♥ (66.75%, paired gain +2.12 points [1.88, 2.35]). Optimal one-card openings 2,512/2,652. Neither puzzle activates a flag.

Keep V2 as default. The phase swap below followed this run. Reserve new seeds for future confirmation.

### Frozen bidding and play swap • 2026-12-13

[Protocol](ml/EVALUATION.md#swapping-frozen-bidders-and-card-players) and [results with model hashes](ml/results/phase-swap.json). Seeds 920000–923999, 4,000 paired matches per combination against each lineup, 32,000 total. No training or puzzle changes. V3-A minus V2 points per match, averaged over the other phase, paired 95% intervals.

| Three opponents | Bidder swap | Play swap | Both phases |
|---|---|---|---|
| V2 | +1.00 [+0.69, +1.30] | −0.18 [−0.66, +0.30] | +0.82 [+0.25, +1.39] |
| Heuristic | −0.02 [−0.35, +0.30] | −0.33 [−0.79, +0.13] | −0.35 [−0.91, +0.20] |

Against V2 the bidding gain was +0.73 with V2 play and +1.26 with V3-A play. Holding V2 play fixed, V3-A bidding reduced overtricks from 25.79% to 23.17%. Holding V2 bids fixed, V3-A play increased them to 26.88%. Exploratory finding with V2 play fixed where V3-A bid higher: +0.46 points per round against V2 and −0.47 against heuristics. Opponent responses can change. Flags are zero during bidding and one training run cannot establish feature causality. Keep V2 default. Open question: which hands drive the opponent-dependent bidding gap?

### V3-A extended • 2026-12-13

[Learning curves and raw results](ml/results/extended/README.md) · [selection check](ml/results/extended/selection.json). Fresh seed 42, 20M linear schedule, entropy 0.005 and other settings unchanged. Training took 6,242s. Milestones and exports in ml/checkpoints/extended/. Use v3a_20000000.onnx for comparison. v3a_best.zip was selected at 12M by the quick check and averaged 69.54/74.05 against heuristics/V2. v3a.zip is the separate last batch at 20,004,864.

On 1,000 paired matches per lineup (930000–930999), 20M scored 71.42 vs three heuristics and 75.94 vs three V2s, gaining +7.67 [6.43, 8.90] and +8.79 [7.62, 9.96] over original V3-A. From 15M to 20M, +0.21 [−0.74, 1.15] and +2.00 [1.08, 2.92]. With V2 bidding, 20M play scored 71.97/74.31. With V2 playing, 20M bidding scored 63.66/67.72. No clear benefit from unmasking voids. One seed and a stretched learning-rate schedule limit attribution.

20M chose A♥ over the guaranteed discard and 5♠ over 7♥. Forcing 7♥ made 72.15% vs 41.80% for 5♠ (2,000 samples, seed 800000, +3.34 points [3.09, 3.58]). No milestone preferred 7♥. Suggested next experiment is a matched entropy comparison on a broader family of hands, keeping features unchanged. Keep V2 default and use new seeds for confirmation.

### Overnight entropy experiment • started 2026-12-13

Published the V3-A benchmark at f0d897d on main. The training checkpoints remain local. Started ml/entropy_run.py from ml/ under launchd. Removed its registration after completion because it kept retrying. Existing-directory checks prevented overwrites. Use a non-restarting job for future runs. Inspect [live log](ml/results/entropy/train.log), ml/checkpoints/entropy-run.log and entropy-run.err before starting any other run. Checkpoints and exports go to ml/checkpoints/entropy/. This run saves 2, 5, 10, 15, 20, 30, 40, 50 and 60M. No feature changes.

Seed 42, entropy coefficient 0.02 down linearly to 0.005 by 10M then fixed. Learning rate matches V3-A extended through 20M then stays at 0.00003. Compare the entropy 20M milestone with v3a-20m first. Test continued training separately against entropy 20M. At each milestone, ml/results/entropy/ gets puzzles (seed 800000, 2,000 samples) and 1,000 matches per lineup (940000–940999, three heuristics, three V2s, three v3a-20m bots). Raw paired deltas subtract v3a-20m. Treat results as a single seed. Check broad strength, both puzzles and exact bids before choosing further feature work.

### Overnight results • 2026-12-14

[All checkpoints and raw data](ml/results/entropy/README.md). Training took 4h 53m. Verified nine exports against report hashes. Use ml/checkpoints/entropy/entropy_60000000.onnx for the 60M result. The separate final batch reached 60,006,400. Against three V3-A bots, win share rose from frozen V3-A’s 25.05% to 32.13% at entropy 20M and 36.08% at 60M. At equal budget the score gain was +0.78 [−0.18, +1.75]. Continuing from entropy 20M to 60M gained +1.24 [0.33, 2.15] against heuristics, +2.22 [1.22, 3.22] against V2 and +2.38 [1.51, 3.25] against V3-A. Scores barely moved from 50M to 60M.

All saved checkpoints from 20M onward chose both 7♥ and the safe 2♠. At 60M, 7♥ made 68.20% vs 47.25% for 3♣ and 45.95% for 5♠. Validate on related unseen hands and matched training seeds before attributing gains to entropy. For speed, profile observation encoding and rollout costs against PPO updates before changing hardware or parallelism.

### Strategy probe and Python throughput • 2026-12-14

[Side-card variants](ml/results/entropy/trump-variants.json) hold the seven and history fixed. The lead switched from 0/35 at 15M to 35/35 at 20M and remained there. No direct evidence of sampling the exact hand. Next compare multiple matched seeds at 20M with the same schedule and broader held-out puzzles.

Cached card suits and canonical rotations, used bit masks for higher cards and wrote voids directly into the observation. Two short seed-42 CPU runs per version, 49,152 steps each, snapshots every 8,192, first batch excluded. Timed rollout plus PPO update throughput rose from 3,390/3,409 to 4,075/4,089 steps per second. Both final policy state dicts matched exactly and 13,500 states matched byte-for-byte on both observation widths and masks. Recheck sustained speed and opponent inference before a port.

### Independent trainer scaling • 2026-12-14

[Method](ml/EVALUATION.md#independent-cpu-trainers) and [timings](ml/results/parallel.jsonl). Two sweeps, 81,920 timed self-play steps per process after warmup. One, two, four, six and eight simultaneous trainers averaged 4,118, 7,187, 11,509, 13,059 and 13,906 total steps/s. All 42 short runs matched policy hashes within each seed. Eight jobs delivered 3.38× aggregate throughput, four delivered 2.80× with less individual slowdown. Project ~3h12 for eight 20M jobs at full concurrency before evaluation and sustained-load effects. train_pairs.py passed a two-job smoke test. Full seed 43–46 study launched below.

### Matched entropy study • launched 2026-12-14 at 10:20 AM Central

Four lower-priority trainers at a time, seeds 43–46, fixed 0.005 vs 0.020 annealed linearly to 0.005 by 10M. Each gets 20M steps, unchanged V3-A features and learning-rate decay. Existing seed 42 is exploratory because it motivated this experiment. Report the four new pairs separately and then all five. Job local.ohhell.pairs.20261214 has KeepAlive disabled. Check ml/checkpoints/pairs.log, pairs.err and entropy-pairs/{plan.json,exit-codes.json} before starting anything else. Training success triggers evaluate_pairs.py on all five pairs, using the 20M milestones, saving to ml/results/entropy-pairs/. Compare annealed minus fixed within each seed on deals 960000–960999 vs three heuristics, V2s and V3-A 20M bots. Check 7♥ and 2♠ and the 2,000-sample rollouts at 800000. Nothing pushed.

### Automated decision review • 2026-12-14

[Report and data](ml/results/discovery60/README.md) · [Decision browser](ml/results/discovery60/index.html) · [Repeatable evaluation](ml/EVALUATION.md#finding-costly-card-choices). Seed 970000. Greedy 60M entropy self-play, 10,000 non-forced decisions with 2–4 cards left. Screen 32 deals each, refine 200 on 256 each, confirm 24 on 2,000 each. All 24 passed the adjusted paired test with 60M playing on. 23 held with V3-A 20M. #5928 reversed from +9.75 [9.44,10.06] to −1.11 [−1.54,−0.69]. #4331 bid two with K♥ 2♥, A♥ flipped. K♥ dominates 2♥ and yielded +7.94 [7.69,8.19]. Position selection precludes error-rate claims. Hidden deals enforce legality without bidding likelihood. Compare future policies against fixed bank and separately mine fresh games. Next test the repeated low-trump discard pattern (#72, #1311, #4616) across seats and ranks on unseen deals. Keep entropy study separate.

### Matched entropy results • 2026-12-14

[All five pairs, raw tournaments and puzzles](ml/results/entropy-pairs/README.md). Study complete at 2:31 PM Central. All eight trainers exited successfully and all ten ONNX hashes matched the reports. At 20M on new seeds 43–46, mean annealed minus fixed match points with approximate 95% t intervals across seeds were +0.71 [−1.47, +2.90] vs heuristics, +0.56 [−0.87, +2.00] vs V2 and +0.21 [−0.82, +1.24] vs V3-A. Only annealed 46 replicated the 7♥ play. Including exploratory 42, both annealed successes chose it on all 35 side-card variants. Other eight policies chose it on none. Safe discard 2/4 vs 1/4 new pairs. Keep both schedules for comparison. Next test broader strategic variation and consider a history-first replay that hides the model choice until the reviewer plays.

### Last-trump rank sweep • 2026-12-14

[Probe](ml/probe_rank.py) and [results](ml/results/entropy-pairs/rank-probe.json). Hold the 8♥ win, 2♥ flip, bids, 3♣ and 5♠ fixed. Vary the remaining heart through all 11 legal ranks. Eight of ten 20M policies assigned every heart less than 0.000031% weight. Annealed 42 favored 4–7 and 9, annealed 46 favored 3–7, 9 and 10. With 60M continuing on 2,000 legal samples per rank (981000), 7♥ made 66.65% vs 47.00% for 3♣ and 45.60% for 5♠. This is a local preference diagnostic, not proof of cause. In the 10k discovery bank 65 positions were leads at bid with three left and a lone 5–9 trump. The bank is not a training log. Consider a matched public rank-count feature ablation before testing network size. Keep rollouts out of training.

### V3-B card counts • started 2026-12-14 at 3:17 PM Central

[Protocol](ml/EVALUATION.md#v3-b-higher-and-lower-card-counts). Four lower-priority trainers, seeds 43–46. Higher and lower unseen same-suit counts divided by 12, 579 inputs including V3-A prefix. Compare with annealed V3-A peers at 20M. Fixed two 384-wide layers and other settings. [Runner](ml/train_counts.py) saves 2, 5, 10, 15 and 20M checkpoints. [Evaluation](ml/evaluate_counts.py) follows under local.ohhell.v3b.20261214. Logs in ml/checkpoints/v3b/{seed}/train.log and ml/checkpoints/v3b.log and v3b.err. Use fresh paired matches 990000–990999. Next isolate network size, keeping the chosen feature set fixed.

### V3-B results • 2026-12-14

[Report and raw results](ml/results/v3b/README.md). All four seeds finished in about 2h13 in parallel. Local model files ml/checkpoints/v3b/{seed}/model_20000000.onnx. V3-B minus matched annealed V3-A in points (approximate 95% t intervals over seeds) vs frozen V3-A +0.25 [−0.69, +1.19], V2 −0.13 [−1.69, +1.44], heuristics −0.65 [−4.06, +2.76]. Hiding counts cost 5.35 [4.14, 6.56] vs frozen V3-A. Masking changes the input distribution, so sensitivity does not imply that counts make learning easier. Saved 10k bank change −0.017 [−0.17, +0.14] per decision. One of four in each group led 7♥, V3-B seed 45 vs V3-A seed 46. Safe 2♠ at 20M fell from 2/4 to 0/4. No model promotion. Added --net-depth and smoke-tested V3-A 3×384 and 2×512 training and export. Full architecture study pending. Use fresh deal seeds and match the previous annealed controls.

### Architecture study launched • 2026-12-14

[Training runner](ml/train_architecture.py) · [Protocol](ml/EVALUATION.md#v3-a-architecture-comparison) · [Evaluator](ml/evaluate_architecture.py). One-shot launchd job local.ohhell.architecture.20261214 runs four trainers at a time, deep (3×384) and wide (2×512) for seeds 43–46, then evaluates against verified annealed 2×384 controls. Logs in ml/checkpoints/architecture/{deep,wide}-{seed}/train.log and ml/checkpoints/architecture.log and .err. Results pending in ml/results/architecture/. Check whether either network retains 7♥ and 2♠ more consistently. Four seeds limit precision.

### Architecture results • 2026-12-15

[Report and four raw seed files](ml/results/architecture/README.md) · [Protocol](ml/EVALUATION.md#v3-a-architecture-comparison). Finished Dec 14 at 11:06 PM Central after 5h26. Eight successful trainers, 40 exports, 36,000 matches. Verified recorded ONNX hashes. Models in ml/checkpoints/architecture/{deep,wide}-{43..46}/model_20000000.onnx. Mean paired point changes at 20M against frozen V3-A, V2 and heuristics respectively were +0.37, +0.71, +1.44 for deep and −0.06, −0.10, −0.10 for wide. All approximate 95% intervals include zero. Deep win share rose 3.07, 3.47 and 3.45 percentage points respectively (secondary). Bank points per decision changed +0.060 [−0.01,+0.13] deep and −0.031 [−0.13,+0.07] wide.

Control/deep/wide chose 7♥ in 1/4, 4/4, 0/4 and safe 2♠ in 2/4, 3/4, 3/4. Deep first chose 7♥ at sampled milestones 5/15/10/10M for seeds 43–46 and kept it at every subsequent check. Deep seed 44 lost the safe discard. Mean deep rollout make rates 66.28% for 7♥ vs 49.90% for 3♣ and 49.09% for 5♠. All deep models favored trump across tested ranks 3–7, 9–J, none of the wide models did. Rank sweeps measure preference only. Hypothesis that depth improves learning needs fresh seeds and new positions, including cases where leading trump hurts. No promotion.

### Depth sweep launched • 2026-12-15

[Protocol](ml/EVALUATION.md#depth-sweep) · [Runner](ml/train_architecture.py) · [Evaluator](ml/evaluate_architecture.py). Started 09:37 Central as local.ohhell.depth.20261215. Both scripts use --depth-study. Seeds 47–50, d2 through d5, width 384 and 20M steps each. All four depths passed the first 200k check. No conclusions yet. Local plan and logs under ml/checkpoints/depth/ with per-run d{depth}-{seed}/train.log, plus ml/checkpoints/depth.log and depth.err. Expect ml/results/depth/ after training. Verify all 16 exits, 80 exports and four reports before interpreting. Update the roadmap and experiment summaries on completion.
