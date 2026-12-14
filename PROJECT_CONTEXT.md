# Oh Hell RL • project memory

Updated 2026-12-13 local time (December 14 UTC). This is a curated handoff from the cloud conversation. Append new findings below and keep the current state accurate.

## Current state

V3-A extended training and evaluation are complete. The 20M milestone is our strongest tested candidate by mean points against both lineups. V2 remains the frozen baseline and browser default. The new model uses 12 extra inputs for known opponent voids. The original 2M phase swap found a bidding advantage against V2 only. Longer training substantially improved card play. See the experiment log below. The patch was applied locally to clean base beba9c43ecdb6008e420ed9a5d0c9035221784da. The separate cloud 200k ONNX model reproduced all five recorded scenario choices locally. Use v3a-20m for the frozen 20M benchmark and v3a-20m-blind for its masked control. The v3a alias remains the original 2M model.

## How we work

The project owner is an experienced frontend developer and Oh Hell player learning neural networks and RL. They call the assistant Astra. Explain why choices work, connect the math to concrete hands and distinguish hypotheses from measured results. Treat human strategy as a source of experiments. Give the owner room to discuss design choices. The priorities are learning, a genuinely strong player and an eventual shareable game with Coach Mode. Frontend polish can wait. Preserve model generations for comparisons, training opponents and eventual selectable difficulty levels.

## Where to look

- RULES.md defines the game. Four players, 10 through 1 ladder, no dealer hook, must follow suit and break trump, exact bids score 10 + bid. Misses earn zero.
- ml/oh_hell/engine.py records public trick histories. encoding.py creates the acting player's observation, env.py handles a single round, policies.py handles self-play snapshots and train.py runs MaskablePPO. The reward is round points divided by ten at the end. Checkpoints are selected by mean score against heuristic opponents.
- ml/EVALUATION.md contains commands and assumptions. ml/results/README.md explains V2 results. ml/scenarios.json holds the actual test hands. The evaluator gives agents a detached public view and only their own hand. Its current scope is round-local decisions without match standings.
- web/src/game/encoding.ts mirrors Python. web/src/ai/onnxBot.ts reads the model input width. The V2 ONNX file stays at web/public/models/oh_hell_v2.onnx. The 200k model is for reference only.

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

Study suit counts and remaining higher or lower cards incrementally. Compare fixed entropy with annealing separately. Explore simulations for decisions, targeted training and later search-guided learning. Avoid hardcoding reward bonuses for a favorite move. Sequence models and variable player counts are future experiments. Coach Mode could eventually show simulated outcomes alongside policy weights.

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
