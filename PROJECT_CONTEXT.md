# Oh Hell RL • project memory

Updated 2027-01-01. This is a curated handoff from the cloud conversation. Append new findings below and keep the current state accurate.

[Research roadmap](RESEARCH_ROADMAP.md) · [Experiment summaries](EXPERIMENT_LOG.md)

## Current state

**January 1 shared bids.** [Results](ml/results/shared-bids/README.md). With identical bids V4 20M beat plain 20M by 2.32 points and plain 60M by 0.54 against V4.8. At 2M four of four matched V3 seeds, two of four early wide V4 seeds and zero compact V4 seeds chose four in the ten-card probe. Check bid coverage early in the entropy studies.

**January 1 legacy bid comparison.** [Results](EXPERIMENT_LOG.md#legacy-opening-bids). The two plain 384×3 models at 20M and 60M opened with four regularly but never five in this sample, even with suit averaging. Forced five helped the plain models on very strong hands. Track four and five separately.

Nick prefers one automated check per hour across the training queue. Keep normal progress quiet and report completion, failures or stalls.

**Next after tonight’s queue.** Nick wants a dedicated bidding layer tested alongside bidding entropy regardless of tonight’s outcome. [Plan](RESEARCH_ROADMAP.md#dedicated-bidding-layer-and-reference-bids). A separate bid-offset diagnostic is optional and deferred. No additional jobs scheduled.

**January 1 early bidding screen complete.** [Results](EXPERIMENT_LOG.md#early-bidding-entropy). Only 0.08 seed 55 retained bid four, making 868 of 1,487 attempts. No final model chose five. The 0.08 pair gained 0.10 points across outside lineups and 1.31 in direct play. Keep the baseline pending replication.

**January 1 longer bidding taper running.** [Runner](ml/train_bid_entropy.py) continues with six 20M jobs on seeds 55 and 56. Long starts 0.02, 0.04 and 0.08 taper to 0.005 by 20M. Compare with saved linear controls (0.02 to 0.005 by 10M). Play uses that control schedule throughout. Both studies share the same evaluation deals. Check ml/results/bid-entropy.log and .err, ml/checkpoints/v4-bid-early and v4-bid-long and corresponding results. One hourly monitor covers both studies. Review bid distributions, makes and strength before deciding on replication.

**January 1 bid coverage added.** [Reporting guide](ml/EVALUATION.md#bid-coverage). Future PPO diagnostics separate sampled bids, greedy bids and probability mass by hand size. Tournament and panel reports include bid counts and exact makes. Panel summaries flag missing bids 3–5 in long hands.

**January 1 higher bid evaluation complete.** [Results](ml/results/v4-high-bids/README.md). V4 controls never opened above three in 60,000 deals at 8–10 cards. A simple higher-bid rule gained 0.59 points and 0.79 percentage points of win share across 8,000 fresh matches against V4.8. Evaluation only.

**January 1 seed 56 follow-up complete.** [Bidder swaps](ml/results/v4-seed56/README.md) · [Log](EXPERIMENT_LOG.md#seed-56-bidding). The two outliers rarely assigned probability to three and never chose it in the opening probe from 2M onward. The control bidder recovered most lost points. Keep both defaults.

**January 1 GAE and gradient cap studies complete.** [Log](EXPERIMENT_LOG.md#gae-lambda-and-gradient-clipping) · [Lambda](ml/results/v4-gae/README.md) · [Cap](ml/results/v4-grad-cap/README.md). Retain lambda 0.95 and joint cap 0.5. Lambda 1.00 lost across all four seeds. Lambda 0.90 and cap 1.0 separately had large losses on seed 56. Raising the cap barely changed mean actor update size despite eliminating most clipping.

**December 31 epoch and minibatch interaction complete.** [Results](ml/results/v4-batch-interaction/README.md) · [Experiment log](EXPERIMENT_LOG.md#epoch-and-minibatch-interaction). Reducing batches from 512 to 256 gained 2.73 points at four epochs and lost 0.03 at six across five outside lineups. Four at 256 took 9% less time than six at 512 but averaged 0.53 fewer points. Retain six at 512.

**December 31 PPO minibatch study complete.** [Results](ml/results/v4-minibatch/README.md) · [Experiment log](EXPERIMENT_LOG.md#ppo-minibatches). Retain six epochs and 512 examples at 20M. Against five outside lineups, 256 gained 0.09 points and 1,024 lost 2.11. Neither saved time.

**December 30 entropy confirmation complete.** [Results](ml/results/v4-entropy-confirm/README.md) · [Experiment log](EXPERIMENT_LOG.md#entropy-confirmation). Retain 0.005 after 10M at the 20M budget. Tapering raised confidence but lost 0.30 points across five outside lineups on fresh seeds 71–74. Direct play was effectively tied.

**December 30 entropy taper complete.** [Results](ml/results/v4-entropy-taper/README.md) · [Experiment log](EXPERIMENT_LOG.md#late-entropy-taper). Tapering the bonus to zero over 10M–20M averaged +0.36 points across five outside lineups but −0.18 in direct play. The independent confirmation above supersedes this screen.

**December 30 PPO epoch study complete.** [Results](ml/results/v4-epochs/README.md) · [Experiment log](EXPERIMENT_LOG.md#ppo-epochs). Keep six epochs for 20M steps. All three alternatives lost points across all six lineups. Four saved 12% of training time but lost 3.55 points directly. Eight took 18% longer and lost 1.42. Equal-time comparisons remain open.

**December 29 initial PPO rate study complete.** [Four-seed results](ml/results/v4-lr-start/README.md) · [Experiment log](EXPERIMENT_LOG.md#ppo-initial-learning-rate). Keep the original linear 0.00030 to 0.00003 schedule at 20M. Starting lower and higher cost 1.32 and 0.67 points respectively in direct play.

**December 29 PPO learning rate study complete.** [Four-seed results](ml/results/v4-lr-tail/README.md) · [Experiment log](EXPERIMENT_LOG.md#ppo-learning-rate-after-10m). All 12 replays matched policy and Adam state at 10M. Higher late rates lost points directly to linear. Accelerated had a small historical edge versus V3-A but no clear panel advantage. Retain linear 0.00030 to 0.00003 for 20M.

**December 28 final encoder runs complete.** [Four-seed report](ml/results/v4-encoder-final/README.md). Nick selected the single-layer 12-wide suit encoder, sum pooling, 96×2 strategy and single 256 scorer as the fixed V4 baseline for PPO tuning. Eight led the historical V3-A benchmark and is a close alternative. No clear direct winner between 8 and 12.

**December 27 queue complete.** [Confirmation](ml/results/v4-strategy-confirm/strategy2/README.md) · [Combined](ml/results/v4-strategy-confirm/combined/README.md) · [256×256](ml/results/v4-scorer-full/README.md) · [Inference](ml/results/v4-strategy-confirm/inference.json). Recommend 96×2 actor and critic strategy, 64 suit encoder, sum pooling and single 256 scorer for the next screen. Four-seed mean 79.01 points and 28.92% win share against V3-A versus V4.8 at 78.55 and 27.86%. Direct comparisons inconclusive. Keep frozen V4.8 as control. Next candidate is a narrower encoder before tuning PPO.

[Critic size and depth](RESEARCH_ROADMAP.md#critic-size-and-depth) is planned after actor selection.

**Overnight results December 27.** [Depth](ml/results/v4-scorer-depth/README.md) · [Compact](ml/results/v4-scorer-compact/README.md) · [Strategy](ml/results/v4-strategy-depth/README.md) · [Gradients](ml/results/v4-scorer-depth/gradients.md). Retain V4.8 pending full-width results. Strongest candidate for confirmation is 96×2 strategy with single 256 scorer, faster and competitive across two seeds. Both actor and critic changed. The actor alone exceeded the cap on 89.32% of sampled late V4.8 optimizer steps, versus 93.28% jointly. See [diagnostic definitions](ml/EVALUATION.md#gradient-diagnostics).

**Modern evaluation panel available.** [Pilot](ml/results/panel-v48/README.md) · [Tactics](ml/results/panel-bank-v1/README.md) · [Method](ml/EVALUATION.md#modern-opponent-panel). Keep historical metrics alongside these results. The new tactical examples are diagnostic only.

**Card scorer width study complete December 26.** [Tournament](ml/results/v4-scorer/README.md) · [Modern comparisons](ml/results/panel-scorers/) · [Tactics](ml/results/panel-scorers/tactics.md). All six 20M runs and 30 export checks passed. Retain V4.8 as working baseline. The 256 scorer led all three direct comparisons in win share on seeds 55 and 56. Wider scorers cost more without consistent gains. Consider testing scorer depth at similar parameter count next.

**Strategy width confirmation complete.** [Four-seed results](ml/results/v4-narrow-four/README.md). Recommend V4.8 (96×3 strategy, encoder 64, sum pooling, card scorer 256) as the working V4 baseline for card scorer tests. Width 128 remains competitive. The suit-averaged original remains the strength benchmark.

**Search depth benchmark complete.** Keep suit averaging alone as the playing benchmark. Investigate where simulation overrides a good choice before increasing search cost.

The matched entropy and V3-B count experiments are complete. V3-B showed no clear strength gain. The architecture study is complete. Depth looks promising, especially on the 7♥ lead. The depth sweep is complete. Two and three layers scored similarly, while four and five lost ground at 20M. Use plain 3×384 with 475 inputs and annealed entropy as the research baseline. The residual study is complete. Five layers benefited most in observed scores but still trailed plain three. Plain three led residual five through 60M on both seeds. Forced neural opponent turns now bypass encoding and inference with the same RNG draw. Keep eight environments by default. The environment study finished. Recommend explicitly using 32 for new speed-focused runs and eight for reproducing older controls. Keep serial opponent inference for routine runs. Batching remains opt-in after a small observed time saving under concurrent load and inconclusive strength results. Pause batching. Four simulation workers led the single-learner screen and improved full-pool throughput 33.7%. The matched 20M study saved 14.3% wall time with no clear score loss. Recommend four workers for isolated runs. Keep serial as the CLI default. The 60M depth study is complete. V4 swap complete. V4 card scorer width study complete. V4.2 complete. V4.3 and V4.4 complete. Use V4.4 (3×256 strategy, 64-wide shared encoder, 256-wide card scorer) as the working V4 baseline. Retain V4.1 as a width control. Prioritize network experiments over further simulation. Wider scoring improved V4 but still trailed plain three. Keep plain 3×384 and use six-way suit averaging as an additional benchmark. Opponent history study complete. Keep the 475-input model as baseline. Continue base training alongside offline [endgame simulation](ml/EVALUATION.md#endgame-lookahead). The fresh 64-sample comparison found no clear benefit. Frontend integration stays separate. Bidding vs play in long rounds remains unresolved. Annealing is promising but inconclusive across seeds. Earlier two-layer 50M and 60M checkpoints remain strong on their own deals. Compare on shared deals before promoting any new policy. V3-A 20M remains the published benchmark. V2 remains the frozen baseline. The mobile-first web app uses V3-A 20M by default. The new model uses 12 extra inputs for known opponent voids. The original 2M phase swap found a bidding advantage against V2 only. Longer training substantially improved card play. See the experiment log below. The patch was applied locally to clean base beba9c43ecdb6008e420ed9a5d0c9035221784da. The separate cloud 200k ONNX model reproduced all five recorded scenario choices locally. Use v3a-20m for the frozen 20M benchmark and v3a-20m-blind for its masked control. The v3a alias remains the original 2M model.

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

### Depth preview • 2026-12-15

[Interim data](ml/results/depth-preview-47.json). Seed 47 only, first sampled 7♥ preference for d2/d3/d4/d5 at 15/10/5/2M (~100/79/46/21 min). Each retained it through 20M. Only d3 missed safe 2♠ at 20M. Against three frozen V3-A bots on the planned 1,000 matches, d2 scored 80.462. Paired d3/d4/d5 differences −0.52 [−1.49,+0.45], −1.51 [−2.50,−0.53], −3.65 [−4.66,−2.64]. Intervals cover deals only. This is a preview of the same evaluation, not extra evidence. Wait for all four training seeds before drawing conclusions. Partial seed 48 puzzle weights are keyed separately by path.

### Second depth preview • 2026-12-15

[Interim data](ml/results/depth-preview-48.json). Seed 48 first favored 7♥ at 15/10/5/5M for d2–d5. All four chose both puzzle moves at 15M. On 1,000 planned deals vs three frozen V3-A bots, 15M d2 scored 79.18, with paired d3/d4/d5 differences −0.96 [−1.96,+0.05], −2.36 [−3.39,−1.32], −4.21 [−5.24,−3.17]. At 20M d2 scored 80.88 with d3 −0.69 [−1.61,+0.22] and d4 −2.60 [−3.63,−1.58]. d5 pending. Intervals cover deals only. Seed 49 d2 first favored 7♥ at 20M and d3 at 10M. Same deals as final study. No selection based on interim results.

### Depth sweep results • 2026-12-16

[Report and four raw files](ml/results/depth/README.md) · [Protocol](ml/EVALUATION.md#depth-sweep). Finished Dec 15 at 22:22 Central after 12h45. All 16 exits successful, 80 export hashes verified. 48,000 matches. Seeds 47–50, 20M each. Against frozen V3-A, paired mean point differences vs d2 and approximate 95% intervals over seeds were d3 −0.10 [−1.08,+0.87], d4 −1.43 [−2.79,−0.06], d5 −2.84 [−4.04,−1.63]. Against d3, d4 −1.33 [−1.98,−0.68] and d5 −2.74 [−3.29,−2.18]. Exploratory contrasts, shared deals. The 10k bank deltas vs d2 were +0.033, +0.021 and −0.004 points per decision, all intervals include zero. See [summary](EXPERIMENT_LOG.md#december-16--depth-sweep) for retention and cost. Keep frozen models. No new training launched.

### Baseline decision • 2026-12-16

Use the plain three-layer configuration as the working control for future experiments. [Depth results](ml/results/depth/README.md) show comparable points to two layers and more consistent early 7♥ preference. This selects a configuration, without promoting a particular seed. Four and five layers remain candidates. See the [residual protocol](ml/EVALUATION.md#residual-connections).

### Residual study launched • 2026-12-16

[Training](ml/train_residual.py) · [Network](ml/oh_hell/residual.py) · [Evaluation](ml/evaluate_residual.py) · [Protocol](ml/EVALUATION.md#residual-connections). Started 09:13 Central under local.ohhell.residual.20261216, a one-shot job with idle sleep inhibited. Four workers, five layers first, then four and three. Four matched seeds 47–50 each. All 60 plain export hashes verified. Local plan and per-run logs in ml/checkpoints/residual/ and launcher output in ml/checkpoints/residual.log and residual.err. Confirm 12 exits, 60 new exports and 12 paired reports in ml/results/residual/ before interpreting. Keep published models unchanged.

### Five-layer residual preview • 2026-12-16

[5M raw preview](ml/results/residual-preview-d5-5m.json). Four paired seeds 47–50 against three frozen V3-A bots on 400 shared deals 1040000–1040399, separate from final testing. Residual 70.89 vs plain 70.42 points, +0.47 [−0.24,+1.18] approximate 95% across training seeds conditional on deals. All four point differences positive. Win shares 17.05% vs 14.67%. Long rounds contributed +0.27. Residual chose 7♥ in 0/4 at 2M and 2/4 at 5M vs plain 2/4 and 4/4. Safe 2♠ at 5M was 3/4 vs 1/4. Interim only, await 20M results across depths.

### Residual results • 2026-12-16

[Report and 12 pair files](ml/results/residual/README.md) · [Protocol](ml/EVALUATION.md#residual-connections). Finished 20:14 Central after 11h01. All 12 trainers exited successfully. Verified 60 new ONNX hashes. At 20M, seeds 47–50, 72,000 matches on fresh shared deals, residual minus plain vs frozen V3-A was +0.22 [−1.50,+1.95], −0.08 [−0.71,+0.55], +0.84 [−0.46,+2.14] for 3/4/5 layers. Bank changes −0.036, +0.005, +0.012 points per decision, intervals include zero. Mean residual training minutes 177/212/260. Five-layer residual recovered +0.48 points in 7–10 card rounds and reduced overtricks from 19.77% to 19.41%. See [puzzle outcomes](EXPERIMENT_LOG.md#december-16--residual-connections). No promotion or new run.

### Long comparison launched • 2026-12-16

[Plan](ml/train_long.py) · [Evaluation](ml/evaluate_long.py) · [Protocol](ml/EVALUATION.md#long-architecture-comparison). Started 21:55 Central under local.ohhell.long60.20261216. Four concurrent runs with seeds 51 and 52. Local logs and plan under ml/checkpoints/long60/, plus ml/checkpoints/long60.log and long60.err. Verify four exits, 36 exports and both reports under ml/results/long60/ before interpreting. Preserve published models.

### Long comparison completed • 2026-12-17

[Results and raw pairs](ml/results/long60/README.md) · [Protocol](ml/EVALUATION.md#long-architecture-comparison). Four successful trainers and 36 verified model hashes, 56,000 matches. Plain three gained +1.62 [+1.08,+2.16] and +0.93 [+0.38,+1.49] points vs residual five against frozen V3-A on fresh deals (95% intervals over deals per seed). Plain three led at all five curve milestones on both seeds. The saved decision bank showed little separation. Keep plain 3×384 as the research baseline. No promotion. Next profile efficiency and compare earlier two-layer models on common deals before deployment.

Seed 52 residual 20M and 30M missed synthetic batched ONNX tolerance. [Recovery script](ml/results/long60/recover52.py) and [diagnostics](ml/results/long60/parity52.json). Retained those intermediate exports after all 2,048 legal choices per model matched PyTorch. All four final exports passed original check. Original launcher log ends in failure. Evaluation recovered separately. Consider making exports resumable.

### Single-trainer profile • 2026-12-17

[Raw timings and hashes](ml/results/rollout-profile.jsonl) · [Method](ml/EVALUATION.md#single-run-speed-profile) · [Benchmark](ml/benchmark_rollout.py). Plain 3×384, seeds 53–54. Mean timed steps/s base 3297, preserve 3775, skip 3917, base32 3821, skip32 4439. Preserve matched full policy hashes on both seeds. Profile seed 53 counted 23,056 forced decisions in 69,779 neural opponent calls. Their total policy calls took 3.00s of 7.49s. Short timings exclude evaluation and use compressed schedules. Other variants changed trajectories. No production change or strength inference.

### Forced opponent moves • 2026-12-17

[Raw data](ml/results/forced.jsonl) · [Method](ml/EVALUATION.md#forced-opponent-moves) · [Runner](ml/benchmark_forced.py). Plain 3×384, seeds 53–54, eight environments, 73,728 steps each including warmup. All policy and value weight hashes matched within seed. Mean timed throughput 3,458 → 3,936 steps/s (+13.8%). Short runs, compressed schedules, no periodic evaluation. Larger-group screening with half the timed updates gave 4,415/4,593/4,709 steps/s at 16/32/64 environments respectively. 64 used a benchmark-only rollout length. No strength comparison across environment counts yet. All 71 Python tests passed.

### Environment count study launched • 2026-12-17

[Trainer](ml/train_environments.py) · [Evaluation](ml/evaluate_environments.py) · [Protocol](ml/EVALUATION.md#environment-count-comparison). Started 19:15 Central under local.ohhell.env-count.20261217 with four concurrent trainers. Seeds 55–58, 20M steps per arm. First two pairs reached 200k in 56.9/57.2s at 32 vs 68.8/67.4s at eight. Early timing only. Local plan and logs under ml/checkpoints/env-count/ plus ml/checkpoints/env-count.log and env-count.err. Verify eight exits, 40 exports, parity flags and four reports under ml/results/env-count/. No default change.

### Environment count results • 2026-12-18

[Report and raw pairs](ml/results/env-count/README.md) · [Protocol](ml/EVALUATION.md#environment-count-comparison). Finished at 00:12 Central in 4h57. All eight exits successful, 40 ONNX hashes verified, zero parity flags, 56,000 matches. Seeds 55–58, plain 3×384, 20M. Under concurrent load average time fell from 148.74 to 130.34 minutes (12.37%). At 10M it fell 14.14%. Mean 32 minus eight points vs frozen V3-A +0.246 [−0.78,+1.27], V2 +0.385 [−0.93,+1.70], heuristics +0.438 [−0.71,+1.58]. Four paired seeds leave uncertainty about smaller losses. Bank change +0.000 [−0.02,+0.02] points per decision. No training defaults changed.

### Batched opponent study launched • 2026-12-18

[Benchmark](ml/results/opponent-batches.jsonl) · [Method](ml/EVALUATION.md#batched-opponent-inference) · [Trainer](ml/train_opponents.py) · [Evaluator](ml/evaluate_opponents.py). Alternating isolated tests at 32 environments gave 4,036 vs 4,644 mean steps/s (+15.1%). Two seeds, 81,920 timed steps each per mode. Deterministic trajectories matched for 3,200 learner moves. Sampling order changes in self-play. One-shot job local.ohhell.batched.20261218 started 08:13 Central with seeds 55–58 matched to the saved 32-environment controls. Check ml/checkpoints/batched.log, batched.err and batched/batched-{seed}/train.log under ml/checkpoints. Verify four exits, 20 new exports and four reports under ml/results/batched/. No default change.

### Batched opponent results • 2026-12-18

[Report and four raw pairs](ml/results/batched/README.md) · [Protocol](ml/EVALUATION.md#batched-opponent-inference). Finished 10:26 Central. Four successful exits, 20 new exports plus controls verified, no parity flags, 56,000 matches. Seeds 55–58 and 32 environments. Mean training time to 20M fell from 130.34 to 128.76 min (1.21%). Prior serial controls ran under a different mix of concurrent trainers. Batched minus serial paired points vs frozen V3-A −0.54 [−2.02,+0.93], V2 −0.37 [−0.81,+0.07], heuristic −0.21 [−0.68,+0.26]. Intervals over four training seeds on fixed deals. Bank +0.002 [−0.02,+0.02] points per decision. All eight policies favored 7♥ by 10M and kept it. Both groups chose 2♠ in 3/4 at 20M. No default change.

### Multicore simulation • 2026-12-18

[Screen](ml/results/multicore.jsonl) · [Full pool](ml/results/multicore-full.jsonl) · [Method](ml/EVALUATION.md#multicore-simulation). One learner, plain 3×384, seeds 61–62. Use `--n-envs 32 --sim-workers 4` for the experimental path. Four workers led both screens. With 20 trained opponents the mean rose from 3,880 to 5,188 steps/s. Deterministic play matched over 1,050 decisions including resets and snapshot eviction. Stochastic opponents have independent Torch streams per process. No strength claim or default change. Next compare matched 20M runs one at a time with the same evaluation schedule.

### Multicore 20M comparison launched • 2026-12-18

One-shot launchd job `local.ohhell.multicore.20261218` started around 19:54 Central with idle sleep inhibited for the job. [Controller](ml/train_multicore.py) runs eight trainers sequentially, then evaluates four pairs. Seeds 55–58 alternate serial-first and workers-first. Check `ml/checkpoints/multicore.log`, `multicore.err`, and `multicore/{serial,workers4}-{seed}/train.log` under the checkpoint directory. Verify eight zero exits, 40 exports with parity checks and four reports under `ml/results/multicore/` before interpreting. Separate time to milestone from full command time. Keep defaults until results are reviewed.

### Matched multicore results • 2026-12-19

[Report and four raw pairs](ml/results/multicore/README.md) · [Protocol](ml/EVALUATION.md#paired-multicore-training-at-20m). All eight exits successful, 40 ONNX hashes verified, no parity warnings. Across seeds 55–58, time including post-training checks fell from 96.10 to 82.36 min (14.3%). Four workers led all pairs on speed. Against V3-A they averaged +0.49 points at 10M and −0.027 [−0.36,+0.30] at 20M. Final V2 delta −0.088 [−0.46,+0.28], heuristic +0.182 [−0.06,+0.42]. Intervals over four seeds on shared deals. Win share changes in percentage points were −0.27, −0.86 and +0.68 respectively. Decision bank delta +0.0025 points per position. At 20M all eight led 7♥, four workers chose 2♠ in 4/4 vs serial 3/4. Recommend four workers for one learner at a time. Concurrent throughput remains untested.

The launchctl submit job restarted after completion. Output guards blocked repeat runs. Job removed. Use a non-restarting job for future studies.

### Plain depth at 60M launched • 2026-12-19

[Controller](ml/train_depth60.py) · [Protocol](ml/EVALUATION.md#plain-depth-at-60m). Started 15:26 Central, GUI launchd job local.ohhell.depth60.20261219 with RunAtLoad and no KeepAlive. Check ml/checkpoints/depth60.log, depth60.err and depth60/d{depth}-{seed}/train.log. Six serially scheduled trainers. Expect six zero exits, 54 checked exports and two reports in ml/results/depth60/. First report after seed 63. Keep plain three as the working baseline pending results. No frontend or rule changes.

### Depth 60M interim • 2026-12-20

[Seed 63](ml/results/depth60/63.json) complete, seed 64 underway at 07:55 Central. On fixed V3-A deals the five-layer deficit narrowed from 2.99 at 20M to 1.16 at 60M. On separate final deals three layers led all lineups. Both five-layer runs chose 2♠ at 2M and 7♥ by 5M (seed 64 checked directly in PyTorch through 20M). Wait for the second trio before deciding.

### Reporting preference • 2026-12-20

For experiment comparisons always show mean points per match, win share (split ties), and bid accuracy (fraction of rounds making the bid) together for each model and opponent lineup. Compare like lineups. Accuracy reflects both bidding and play. Keep the round score reward for now. The active depth controller loaded the old renderer at launch. Use [seed 63 comparison](ml/results/depth60/seed-63-comparison.md) and rebuild the combined table from both JSON reports using [report_metrics.py](ml/report_metrics.py) when seed 64 finishes.

### Plain depth at 60M complete • 2026-12-21

[Combined results](ml/results/depth60/comparison.md) · [Seed 63](ml/results/depth60/63.json) · [Seed 64](ml/results/depth60/64.json). Six successful exits, 54 ONNX hashes verified, zero parity warnings. Three/four/five layers against frozen V3-A on independent final deals averaged 81.96/81.37/80.61 points, 34.48/32.82/31.93% win share and 73.12/72.72/72.05% exact bids. Three led all three metrics against all lineups on average, and beat five on the decision bank on both seeds. Five narrowed the fixed-deal points deficit from 3.00 at 20M to 1.00 at 60M. Both five-layer runs kept both puzzle choices from 5M onward. Mean hours 3.36/4.25/5.62, with substantial timing variation. Two seeds and one schedule limit generalization. Recommend plain 3×384 for the next round-level information experiment.

### Opponent card history launched • 2026-12-21

[Study](ml/train_history.py) · [Protocol](ml/EVALUATION.md#opponent-card-history). GUI job local.ohhell.history.20261221 launched 10:17 Central. Four sequential 20M history runs, each followed by evaluation against the corresponding frozen four-worker control. Read ml/checkpoints/history.log, history.err and history/{seed}/train.log. Check four exits, 20 new exports and four reports in ml/results/history. All 86 tests passed and a short four-worker run completed with evaluation smoke checks. The 631-input models are research-only. No browser update.

Preference: prioritize the strongest practical round-level model before simulation. Test public information additions separately. Distinguish fresh tournament outcomes from decision-bank estimates based on a single older policy's states, sampled hidden deals and fixed continuation.

### Opponent history recovery • 2026-12-21

The original study stopped at the 7.8M log entry on seed 55, with no completed seeds. Original 2M, 5M and best 5.6M archives passed ZIP integrity checks. Keep those in place. The archives omit the live opponent pool and game states. Restarted seed 55 from scratch at 11:19 Central with identical settings and verified control hashes. The new one-time GUI job local.ohhell.history.20261221.restart1 uses train_history.py --run-name history-restart1. Monitor ml/checkpoints/history-restart1.log, history-restart1.err and history-restart1/{seed}/train.log. Use ml/results/history-restart1 for reports. Do not combine with the interrupted run.

### Opponent card history complete • 2026-12-21

[Results and four seed reports](ml/results/history-restart1/README.md) · [Protocol](ml/EVALUATION.md#opponent-card-history). All four restart runs exited successfully. Verified 20 new and 20 control model hashes with zero new parity flags. At 20M the 631-input policy scored lower in all 12 seed/lineup comparisons. Against V3-A, baseline vs history averaged 79.43 vs 77.72 points, 29.70% vs 26.07% win share and 71.14% vs 69.81% exact bids. History minus baseline −1.71 [−1.91, −1.51] points over four seeds on shared deals. Hands 7–10 accounted for 1.24 of the gap. Excess tricks rose from 18.02% to 19.36%, shortfalls stayed near 10.84%. Hiding history helped all four seeds by +0.47 [+0.11,+0.84] on average. The 10M deficit was 2.52 on separate deals. Both the 7♥ and 2♠ choices declined from 4/4 to 3/4 and 1/4 respectively. The decision bank favored baseline on all seeds. Keep 475 inputs. This comparison also changes initialization and parameter count. Masking tests sensitivity and cannot explain the cause.

### Non-trump suit symmetry • 2026-12-21

[Diagnostic](ml/check_suit_symmetry.py) · [Raw counts and hashes](ml/results/suit-swap-20m-detail.json). Replayed 10,000 non-forced card decisions from the discovery60 bank with canonical non-trump suits 1 and 2 swapped throughout. Inverted the swap before comparing greedy moves. Checked legal sets, player and trick counts. Across seeds 55–58 at 20M, baseline/history changed 23.48%/26.13% of choices. On 5,027 positions with a single legal suit, ranks changed 21.02%/24.46%. On 4.16%/5.43% of all positions both different choices had at least 80% policy probability. These are sensitivity measures on one bank and one swap, with no estimate of point loss. Cards may be strategically equivalent. No hidden-deal rollout labels were used.

### Six-way suit averaging • 2026-12-22

[Report and per-seed data](ml/results/suit-average-60m/README.md) · [Evaluator](ml/evaluate_suit_average.py) · [Timing](ml/results/suit-average-60m/timings-us.json). Frozen plain-three 60M seeds 63/64 against three V3-A 20M opponents on the same 1,000 fresh deals starting at 1,170,000. Map six permutations of non-trumps back to original actions, mask, softmax per row and average probabilities. Greedy play with first-index tie breaking. Points 82.56 → 83.54, split win share 35.83% → 37.77%, bids made 73.56% → 74.41%. Paired differences +0.770 and +1.181. Intervals cover deals only. Median local CPU time per choose call 25.7 → 58.5 μs (seed 63, first 1,000 bank decisions, six alternating passes after 50 warmups). No training or browser changes. Supports testing shared suit encoders, without establishing training efficiency or a causal mechanism.

### V4 shared suits underway • 2026-12-22

[Architecture](ml/oh_hell/suit_policy.py) · [Study](ml/train_v4.py) · [Protocol](ml/EVALUATION.md#v4-shared-suits). Started 10:43 Central, GUI job local.ohhell.v4suits.20261222 with no automatic restart. Check ml/checkpoints/v4-suits.log, v4-suits.err and v4-suits/{seed}/train.log. Four sequential 20M runs, each followed by an interim report under ml/results/v4-suits. Expect four successful exits and 20 new exports. Compare points, win share and bid accuracy against original and suit-averaged controls. No live model or frontend changes. 92 tests passed, including symmetry and gradient checks. A 32,768-step smoke run saved and reloaded, exported and passed a small tournament rehearsal.

### V4 interim • 2026-12-22

[First report](ml/results/v4-suits/55.json) favors suit averaging over original and V4 in all lineups. All five seed 55 exports passed parity. Seed 56 reached 7M at 12:25 Central. Wait for seeds 56–58 before drawing conclusions. Consider a 256-wide strategy comparison if warranted.

### V4 shared suits complete • 2026-12-23

[Combined results and four seed reports](ml/results/v4-suits/README.md) · [Protocol](ml/EVALUATION.md#v4-shared-suits). Four zero exits, 20 new exports and 20 controls verified, zero parity flags. Mean training command 73.63 min. At 20M averaged > original > V4 by points across all 12 seed/lineup comparisons. Against V3-A, original/V4/averaged scored 79.69/75.99/81.20, win shares 29.31/24.23/32.13%, exact bids 71.28/68.48/72.56%. V4 minus original −3.70 [−5.28,−2.11] points across four training seeds on fixed deals. Hands 7–10 accounted for −2.55. Taking too many tricks rose from 18.09% to 20.05%. At 10M V4 trailed by 4.05 on different deals. All eight chose 7♥ by 20M, original 4/4 and V4 3/4 chose 2♠. The bank favored original on all seeds. Keep plain three as control and include averaged inference as a benchmark. Proposed diagnostic: cross original and V4 bidders and players before changing architecture. No promotion.

### V4 bidding and play swap • 2026-12-23

[Report and four seed pairs](ml/results/v4-swap/README.md) · [Protocol](ml/EVALUATION.md#v4-bidding-and-play-swap). All 32,000 matches completed and both unchanged controls reproduced. Original and V4 bidders agreed on 85.69% of rounds. Switching to V4 averaged −0.62 points [−1.45,+0.20] for bidding and −3.07 [−4.43,−1.72] for play against V3-A. The play loss was larger on all four seeds. Interaction +0.40 points. Estimated share of total deficit from play is 83% when averaging both settings of the other phase. This localizes a weakness to the play policy, without identifying its architectural cause.

### V4 card scorer 256 launched • 2026-12-23

[Controller](ml/train_card_width.py) · [Method](ml/EVALUATION.md#v4-card-scoring-width). Started around 08:53 Central. One-time GUI job local.ohhell.card256.20261223. Monitor ml/checkpoints/v4-card256.log, v4-card256.err and v4-card256/{seed}/train.log. Verify four successful exits and 20 exports. Read ml/results/v4-card256/README.md and per-seed reports. Keep the suit encoder at 64 and strategic width 384 for this test. No changes to frozen models or browser.

[15M preview](ml/results/card256-preview-55-15m.json) on seed 55 was inconclusive. Keep separate from the prespecified 10M and 20M comparisons.

### V4 card scoring width complete • 2026-12-23

[Full comparison and four seed reports](ml/results/v4-card256/README.md) · [Protocol](ml/EVALUATION.md#v4-card-scoring-width). Four successful exits, verified 20 new and 40 control hashes, no new parity warnings. At 20M the 256-wide scorer beat 128 in points in all 12 seed/lineup comparisons. Against V3-A, 76.01 → 77.09 points (+1.081, approximate 95% interval +0.36 to +1.80 across four seeds on fixed deals), 24.18 → 25.91% win share, 68.55 → 69.39% exact bids. Hands 7–10 contributed +0.80. Excess tricks fell 19.95 → 19.05%. Gains vs V2 (+0.37) and heuristic (+0.42) were smaller. The 256 variant trailed original by 2.68 points and averaged original by 4.52 vs V3-A. Bank improved on all four seeds, 7♥ stayed 4/4 and 2♠ fell from 3/4 to 2/4 at 20M. Training averaged 93.71 min vs prior V4 73.63 under different workloads. Proposed next comparison: 128 vs 64 suit features at fixed 256 card width. No promotion.

### V4.2 suit encoder launched • 2026-12-23

[Controller](ml/train_suit_width.py) · [Method](ml/EVALUATION.md#v42-suit-encoder-width). Started at 20:50 Central, one-time GUI job local.ohhell.suit128.20261223. Check ml/checkpoints/v4-suit128.log, v4-suit128.err and v4-suit128/{seed}/train.log. Four sequential 20M jobs with reports after each in ml/results/v4-suit128. Verify four zero exits and 20 new exports. Primary comparison is suit128 vs card256 on fresh V3-A deals. Keep production models unchanged. All 97 tests passed, including the new width pair, and the small end-to-end evaluation rehearsal succeeded.

### V4.2 complete • 2026-12-24

[Table and seed reports](ml/results/v4-suit128/README.md) · [Protocol](ml/EVALUATION.md#v42-suit-encoder-width). Four zero exits, 20 exports without parity flags and all 80 checkpoint hashes verified. At 20M the 128-wide suit encoder lost on points to V4.1 in all 12 seed/lineup pairs. Against V3-A, V4.1 → V4.2 was 76.75 → 75.19 points, 25.12 → 22.21% win share and 69.16 → 67.81% bids made. Paired difference −1.564 [−2.40,−0.73] across four training seeds on fixed deals. Hands 7–10 contributed −0.96. V2 and heuristic differences −1.41 and −1.22. Both puzzle choices correct on all four V4.2 seeds at 20M, but all four lost on the fixed decision bank. Training averaged 93.47 min. Keep V4.1 as the V4 reference. No promotion. A possible next test is a second 64-wide encoder layer before pooling.

### V4.3 and V4.4 launched • 2026-12-24

[Controller](ml/train_v4_screen.py) · [Protocol](ml/EVALUATION.md#v43-and-v44-screen). Started 08:03 Central. One-time GUI job local.ohhell.v4screen.20261224 runs deep-55, compact-55, compact-56, deep-56 sequentially. Read ml/checkpoints/v4-screen.log, v4-screen.err and v4-screen/{deep,compact}/{seed}/train.log. Expect four zero exits, 20 new exports, two reports and README under ml/results/v4-screen. Compare each with card256 (V4.1). Checkpoints retained separately. Both variants passed smoke training, export and a small tournament rehearsal. 101 tests passed.

### Endgame simulation pilot • 2026-12-24

[Method](ml/EVALUATION.md#endgame-lookahead) · [16 samples and raw reports](ml/results/lookahead-16/README.md) · [64 samples and raw reports](ml/results/lookahead-64/README.md). Plain three 60M seeds 63 and 64 shared 400 matches against V3-A. Original scored 81.27 points, 35.12% win share and 72.35% exact bids. Six-way averaging reached 82.90, 36.31% and 73.72%. Adding search in the last three tricks gave 82.60, 35.67% and 73.41% at 16 samples. The exploratory follow-up at 64 on the same deals gave 83.14, 37.42% and 73.86%. Search averaged 4.8 and 18.1 ms per eligible decision respectively. All per-seed paired 95% intervals for points and win share versus averaging include zero. Simulation assumes V3-A opponents and uniform legal hidden hands. Test 64 on new deals before drawing conclusions.

[Middle trump diagnostic](ml/results/lookahead-16/trump-diagnostic.json) used 1,024 shared allocations. Both averaged models already led 7♥. It made the bid 709 times versus 480 for 3♣ and 459 for 5♠.

### Full-round simulation timing • 2026-12-24

[Raw timings](ml/results/lookahead-full-timing.json) · [Method](ml/EVALUATION.md#full-round-timing). Two 60M models on eight shared deals, one searching seat with 64 samples and unchanged bidding. Across 16 matches, 559 searches, mean match time 3.92 seconds. Decisions with five and ten cards averaged 110 and 369 ms respectively. A two-worker 400-match study per model would take roughly 26 minutes for the full search arm under similar load. Timing only. Test strength separately against averaging and three-card search.

### Search depth and V4 screen complete • 2026-12-24

[Search results](ml/results/search-depth-64/README.md) · [63](ml/results/search-depth-64/63.jsonl) · [64](ml/results/search-depth-64/64.jsonl). Verified 3,200 matches on 400 shared deals. Against V3-A, averaging alone scored 83.93 with 36.27% win share and 74.71% exact bids. At 64 samples the 3, 5 and 10 card limits scored 83.38, 83.28 and 83.51. All win share intervals versus averaging included zero. The three-card point difference was −0.55 [−1.07, −0.03] before accounting for multiple comparisons. Full search changed 8,281 of 27,407 eligible decisions. No consistent gain. The scheduler retried after completion and the existing directory guard prevented overwrites. Removed the registration.

[V4 results](ml/results/v4-screen/README.md) · [55](ml/results/v4-screen/55.json) · [56](ml/results/v4-screen/56.json). All four 20M jobs exited successfully. Verified ONNX hashes and reviewed 20 export checks. V4.3 lost 1.90 and 1.43 points against V3-A relative to V4.1. V4.4 changed by +1.25 and −0.26. Compact led V4 variants on average across each opponent lineup but remained behind the averaged original. Confirm with more seeds.

### Four-seed V4.4 and V4.5 comparison • 2026-12-25

[Results and four raw reports](ml/results/v4-pooling-four/README.md) · [Protocol](ml/EVALUATION.md#four-seed-pooling-comparison). All six overnight jobs exited successfully. Checked ONNX hashes and 30 new export checks without warnings. At 20M against V3-A, V4.1 scored 76.64, compact V4.4 scored 77.40 and V4.5 scored 76.62. Compact minus V4.1 averaged +0.75 points (approximate 95% interval −0.40 to +1.90) and pooling minus compact averaged −0.78 (−2.88 to +1.33). Compact led V4 variants on average points against all three lineups. Recorded mean training minutes were 93.7, 69.9 and 71.8 respectively under potentially different loads. V4.5 chose 7♥ at 2M on all four seeds versus one for compact, but both reached four by 20M. Keep compact as the V4 baseline. Early recognition on a single hand did not predict a broader gain.

### V4.6 and V4.7 strategy width • 2026-12-25

[Table](ml/results/v4-strategy/README.md) · [55](ml/results/v4-strategy/55.json) · [56](ml/results/v4-strategy/56.json). Four zero exits, 20 export checks without warnings, ONNX hashes verified. At 20M against V3-A, widths 384, 256, 192 and 128 averaged 77.04, 77.53, 78.06 and 78.22 points in 85.9, 70.7, 64.3 and 59.1 training minutes on these two seeds. Historical wall times can reflect load. Width 128 gained 0.47 and 0.90 points over 256. Hands 7–10 accounted for 0.63 of the 0.68 mean gain. Both 128 runs chose 7♥ at 20M. Width 192 led V4 on points at 10M. Two seeds cannot resolve the small gap between 128 and 192. Confirm 128 against 256 on additional seeds.

### V4.7 confirmation and narrower widths • 2026-12-26

[Full table](ml/results/v4-narrow-restart/README.md) · [55](ml/results/v4-narrow-restart/55.json) · [56](ml/results/v4-narrow-restart/56.json) · [57](ml/results/v4-narrow-restart/57.json) · [58](ml/results/v4-narrow-restart/58.json). Six successful 20M runs including preserved 57 and restarted 58. Verified ONNX hashes and 30 export checks without warnings. Against V3-A, 128 gained 0.86 points over 256 across four seeds (approximate 95% interval +0.35 to +1.37 on fixed deals). On 55 and 56, widths 128, 96 and 64 averaged 78.22, 78.78 and 77.90 points in 59.1, 56.3 and 53.8 minutes. Width 96 changed points by −0.08 and +1.21 versus 128. Width 64 placed last among these three on seed 55 and first on 56. Confirm before inferring a minimum useful width.

### Four-seed strategy width confirmation • 2026-12-26

[Table](ml/results/v4-narrow-four/README.md) · [55](ml/results/v4-narrow-four/55.json) · [56](ml/results/v4-narrow-four/56.json) · [57](ml/results/v4-narrow-four/57.json) · [58](ml/results/v4-narrow-four/58.json). Four new jobs exited successfully, with 20 new export checks and no warnings. Verified ONNX hashes. On 2,000 shared matches per seed against V3-A at 20M, widths 128, 96 and 64 averaged 78.26, 78.55 and 77.94 points in 59.64, 56.28 and 55.06 training minutes. Width 96 led each rival on two seeds. Its approximate 95% intervals for point gains across fixed deals include zero against both. Width 64 had the largest observed variation. Favor 96 for iteration. Plain three averaged 79.73 in 82.36 minutes. Equal-time strength remains untested.
