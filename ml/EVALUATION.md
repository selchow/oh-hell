# Measuring Oh Hell agents

From `ml/`, use Python 3.12 and uv. The evaluator only needs NumPy and ONNX
Runtime. The saved runs used NumPy 2.3.5 and ONNX Runtime 1.32.0 on CPU.

```sh
uv run --no-project --with numpy --with onnxruntime python evaluate.py tournament --output results/local.json
uv run --no-project --with numpy --with onnxruntime python evaluate.py scenarios --agents v2 heuristic --samples 2000 --seed 800000 --output results/local-scenarios.json
uv run --no-project --with numpy --with onnxruntime --with pytest python -m pytest -q tests/test_engine.py tests/test_encoding.py tests/test_evaluation.py
```

For a smoke test use `--matches 4` or omit `--samples`. Use `--agents v2 path/to/candidate.onnx`
to measure changes relative to V2 for a compatible ONNX export. The CLI also accepts
`heuristic` and `random` for either side. Without an output path the report prints
to the terminal.

## Tournament protocol

- The first candidate is the paired reference. For each opponent type, the
  other three seats use independent decisions from the same frozen policy.
  ONNX uses the highest legal logit, matching the browser's top choice.
- Each candidate plays the same 1,000 full matches per opponent type by default.
  Match i uses seed 410000 + i, candidate seat i modulo four, a seeded starting
  dealer and the standard 10 through 1 ladder. Deal randomness is independent
  of the players. All opponent tables reuse these seeds.
- A tied winner receives 1 divided by the number of winners for reporting.
  Match points follow RULES.md. A round with too many tricks means tricks > bid.
- Intervals are approximate normal 95% intervals over independent match results
  or paired differences. Check the paired interval for an improvement over the
  reference. Tiny runs only test wiring. These intervals measure deal variation,
  not variation across independent training runs.
- Keep results/v2.json as the development baseline. Once results influence
  model design, use a fresh, disjoint range for final evaluation. Record the seed
  before looking at scores. Avoid using benchmark deals as training examples.

## Scenarios

In scenarios.json hands are in seat order. Bids and plays are in chronological
order starting left of the dealer. The engine replays each decision and checks
legality. Use expected for a known safe action and omit it for open questions.
The ace-discard case tests a guarantee. Other plays can succeed on some deals.

The exhaustive one-card test covers only the first bidder, who also leads.
Given a hand and flip, every triple of 50 unseen cards is equally likely.
If k cards beat the lead, the chance of winning is C(50-k,3) / C(50,3).
Compare 11p for bidding one with 10(1-p) for zero. This optimizes expected
round points. Match standings could change the objective.

With --samples, cases marked simulate get paired rollouts. Shuffle unseen cards
including the undealt stock, reconstruct initial hands, and reject deals where
the public plays would have been illegal. The hidden cards in the fixture are
used only to validate the setup. Each legal move is forced on the same sampled
deals. The named agent then controls all seats, each seeing only its own hand.
Compare moves within a policy. Changing policies also changes the opponents.
Bids and earlier choices are not weighted for plausibility, so these estimates
are conditional on a simplified model of the table. They are not proofs.

## Adding an engine or a new observation format

Implement choose(view, rng) and register a name in evaluate.py's load function.
The view is a detached OhHellRound with all other hands blank, public trick
records intact and no future deck. Return a bid or a real card ID, depending
on phase. Use the supplied RNG and keep agents stateless between calls.
The current interface evaluates round-local strategies without match scores.
Use a separate adapter for each encoding version. Preserve V2's encoder, ONNX
file and SHA when exporting a new version under a new name.

Training can use a separate stream of generated positions, sample opponents
from frozen checkpoints and learn from rollout comparisons. Keep the true game
score as the reference metric. A hand-coded reward for leading trump could
teach the wrong move whenever the remaining trumps are weaker.

## V3-A experiment

The optional 475-input encoder appends a 3 × 4 matrix to the 463 V2 values.
Rows run clockwise from the seat on the left. Columns use the same suit
rotation as the cards, starting with trump. A one means the player has failed
to follow that suit in a completed trick or the current one. A zero means
unknown. No flags carry over between rounds. Both encoders share the 63 actions.

Run from ml/ in the training environment. These commands preserve the V2 files.

```sh
python train.py --include-voids --save-path checkpoints/oh_hell_v3a.zip
python export_onnx.py --checkpoint checkpoints/oh_hell_v3a_best.zip --output ../web/public/models/oh_hell_v3a.onnx
python evaluate.py tournament --agents v3a v2 v3a-blind --output results/v3a.json
python evaluate.py scenarios --agents v3a --samples 2000 --seed 800000 --output results/v3a-scenarios.json
```

The first agent is the paired reference. Negative paired differences here
favor V3-A. The blind control uses the same trained V3-A weights and zeros
the 12 new features at inference. This tests reliance on public voids during
play. It does not isolate the effect of training with them. Such a comparison
would require retraining both architectures across several seeds. Neither of
the original two endgame puzzles has an opponent who has shown a void.

## Swapping frozen bidders and card players

Run from `ml/` with the local environment. Use an unused output filename.

```sh
.venv/bin/python phase_swap.py --seed 920000 --matches 4000 --output results/phase-swap-replay.json
```

A and D use V2 and V3-A respectively throughout. B bids with V2 and plays
with V3-A. C bids with V3-A and plays with V2. Only the candidate swaps.
The two primary comparisons average the change from V2 to V3-A in one
phase over the two choices for the other phase. Apply weights within each
match before computing approximate 95% intervals. Interaction is D−C−B+A.
Results against different opponent groups share deals. Treat conditional
breakdowns as exploratory. A bid change can also change later opponents'
bids and everyone’s card choices. Both models see no known voids at bid
time. These comparisons test the frozen policies, not feature causality.

## V3-A extended schedule

Original run command from `ml/` (use separate directories for any repeat).
The 20M budget also stretches the learning-rate decay. Milestones capture the
policy at the named callback step before the pending PPO update, as in the
2M run. Keep the last batch and heuristic-selected best files separate.

```sh
.venv/bin/python -u train.py --include-voids --timesteps 20000000 \
  --milestones 1000000 2000000 4000000 6000000 8000000 10000000 15000000 20000000 \
  --save-path checkpoints/extended/v3a.zip | tee results/extended/train.log
.venv/bin/python extended_eval.py
```

The evaluator can also follow the live log with `--wait`. It skips completed
JSON files. Use the frozen V2 and original V3-A ONNX models. Match seeds
930000–930999 are shared by all milestones and both opponent groups.
Each score list is ordered by seed. Paired estimates subtract the named
reference, so blind relative to full is positive if hiding flags helps.
Bid-only and play-only swap one V2 phase for the milestone model. Puzzle
rollouts use seed 800000 with 2,000 samples per move. Compare moves within
a checkpoint because all seats use that policy after the forced move.
Treat intermediate comparisons as exploratory. The primary comparison is
the preselected 20M milestone against original V3-A, with a within-run
comparison to 2M. A single trajectory cannot measure training variance.

Run `python extended_report.py` from the training environment after all
milestones finish to refresh the results table and curve. For the extra
selection check, export v3a_best.zip from checkpoints/extended to the
same directory as v3a_best.onnx. Use evaluate.py tournament with the best,
20M and 15M ONNX paths in that order and seed 930000. In selection.json
the reference is the trainer-selected 12M model.

## Frozen 20M benchmark

Use `v3a-20m` as a candidate or opponent. Its masked control is
`v3a-20m-blind`. The older `v3a` name still selects the 2M checkpoint.
All three named exports have SHA-256 checks. Future experiments can use
the 20M model as both a paired reference and an opponent, retaining the
other lineups to check whether gains transfer. Use new filenames for
candidate exports and fresh deal seeds for confirmation.

## Independent CPU trainers

From ml/, repeat the [parallel benchmark](results/parallel.jsonl) with a new filename.

```sh
.venv/bin/python benchmark_parallel.py --jobs 1 2 4 6 8 8 6 4 2 1 --output results/parallel-repeat.jsonl
```

Each trainer uses the V3-A configuration with fixed entropy, a separate seed
starting at 42 and a separate temporary checkpoint directory. Snapshots every
8,192 steps allow self-play immediately after the first batch. Workers wait
for one another after that warmup. The next ten full batches include rollout
and update time. Throughput divides total steps by time from first start to
last finish, including stragglers. This excludes startup, periodic evaluations
and final serialization. Compare policy hashes only within the same seed
and batch count. Two short passes do not establish sustained throughput.

| Jobs | First pass steps/s | Return pass steps/s | Mean total steps/s | Relative to one |
|---:|---:|---:|---:|---:|
| 1 | 3,982 | 4,253 | 4,118 | 1.00× |
| 2 | 7,015 | 7,359 | 7,187 | 1.75× |
| 4 | 11,552 | 11,466 | 11,509 | 2.80× |
| 6 | 13,098 | 13,020 | 13,059 | 3.17× |
| 8 | 13,862 | 13,950 | 13,906 | 3.38× |

To train the proposed eight new models, use a fresh output directory.

```sh
.venv/bin/python train_pairs.py --jobs 8 --seeds 43 44 45 46 --steps 20000000 --output checkpoints/entropy-pairs
```

Each seed gets fixed entropy 0.005 and linear 0.020 to 0.005 through the
first half of the run. Both use the regular snapshot interval, learning rate
schedule and training evaluations. The launcher records a plan, per-run logs
and checkpoints, and exit codes. For the paired study use model_20000000.zip
from each directory, before the pending PPO update, consistent with seed 42.
Export and tournament evaluation are separate from this training command.

## Finding costly card choices

From ml/ with the training environment active, use a new directory. A fresh
checkout can replace the local 60M path with `v3a-20m`. To compare policies
on identical positions, use `compare_bank.py` or pass a previous
`--bank results/discovery60/bank.json` to discover.py. Choose a fresh seed
when validating new hypotheses.

```sh
python discover.py --model checkpoints/entropy/entropy_60000000.onnx --output results/new-study
python recheck_discovery.py results/new-study --continuation v3a-20m --output results/new-study/recheck.json
python discovery_report.py results/new-study
python compare_bank.py results/new-study --model v3a-20m --output results/new-study/v3a-20m.json
```

Open the standalone index.html in the output directory. For a quick check
use `--positions 50 --shortlist 10 --finalists 3 --samples 8 16 100`.
The [first study](results/discovery60/README.md) describes the assumptions.

The bank stores full initial hands strictly for legal replay. Each retained
decision has multiple legal moves and 2–4 cards remaining. The generator
takes consecutive eligible decisions across all seats in greedy self-play
without conditioning on success. Screening, refinement and confirmation
use independent RNG streams keyed by seed, stage and position. Unseen
cards are uniform over legal allocations including stock, accounting for
voids and forced early trump leads. Every legal move faces the same deals.
The selected policy continues in every seat unless --continuation is set.
No inference from bid or play likelihood. Outcome is exact round bid.

The top 200 gaps on 32 samples get 256 fresh samples. Nominate a single
challenger per position from refinement and test the 24 largest gains on
2,000 fresh samples each. Use one-sided exact paired sign tests on
discordant makes with Bonferroni adjustment over finalists. Point intervals
are approximate, unadjusted and describe deal uncertainty. Screening gaps
are selection-biased. Never interpret the shortlist as an error rate.

For fast model comparisons, compare_bank.py scores each alternative policy's
first choice using saved screening outcomes for all positions. It averages
the paired change per decision within each match, then weights matches
equally, dropping the last potentially partial match. Positive favors the
new policy. The interval uses match means. This measures one move with
fixed continuation on the source model's distribution. Do not sum the
changes into a match prediction. Keep disjoint deals for confirmation.

## V3-B higher and lower card counts

Use `--include-counts` for the 579-input policy, which includes all 475 V3-A
values. Slots 475–526 count unseen higher cards of the same suit. Slots
527–578 count unseen lower cards. Both blocks use the canonical action
index, divide by 12, and leave unheld cards zero. Exclude the flip, the
actor's hand, completed tricks and the current trick. Stock is unseen.
Old model widths and the V2 browser default stay unchanged.

The local study uses `train_counts.py` then `evaluate_counts.py` from ml/.
These scripts require unused checkpoints/v3b and results/v3b directories.
Preserve these directories and use distinct names for future studies.
Compare seeds 43–46 against the corresponding annealed V3-A 20M control
from the entropy study. Training settings match, including the 384 × 384
hidden layers. The wider input adds 79,872 trainable parameters across
actor and critic and changes initialization. Use the 20M milestone
before the pending PPO update. Intermediate milestones track puzzle
choices, not general strength.

Use 990000–990999 for paired matches against each lineup. Primary outcome
is mean match score vs three frozen V3-A 20M opponents, averaged over
training seeds. Also check V2, heuristics, win shares, exact bid rates,
opening bids, the 7♥ rank sweep, 2♠ and the 10,000 recorded decisions.
The masked model zeros only the 104 new fields. Masking tests inference
sensitivity and may put the model in unfamiliar states. The 24 selected
decisions are exploratory. Their gains use the saved 60M continuation.

Run `python report_counts.py` to verify the local hashes and regenerate the
[seed-level results](results/v3b/README.md). Nondefault architectures use
`--net-depth` and `--net-width` for both policy and value networks. The
defaults remain two layers of 384. Use a fresh explicit save path per seed.

## V3-A architecture comparison

Run `.venv/bin/python train_architecture.py` followed by
`.venv/bin/python evaluate_architecture.py` from ml/ with fresh output paths.
The training plan checks saved annealed control arguments and model hashes.
Use seeds 43–46, 475 inputs, entropy 0.02 to 0.005 by 10M, 20M total per
model and four concurrent trainers. Compare 3×384 and 2×512 separately to
the existing 2×384 models. Parameter counts and initialization vary.

Primary measure is mean paired points against three frozen V3-A 20M bots.
Each lineup uses match seeds 1010000–1010999 and rotating seats. V2 and
heuristic lineups, win shares, saved decision bank, rank probes and puzzles
are secondary. Report both contrasts with approximate individual 95% t
intervals over four seeds, conditional on deals. Check 2/5/10/15/20M puzzle
choices for retention in new networks. Controls have only 20M available.

## Depth sweep

From ml/ on a fresh checkout with training dependencies installed, run

```sh
.venv/bin/python train_architecture.py --depth-study
.venv/bin/python evaluate_architecture.py --depth-study
```

Run evaluation after all trainers exit successfully. These commands reserve
checkpoints/depth and results/depth respectively and refuse existing paths.
The local background job already chains both commands. Each seed 47–50 gets
2, 3, 4 and 5 layers of width 384 in both networks, V3-A observations, entropy
0.020 to 0.005 by 10M, 20M steps. Save 2/5/10/15/20M for puzzle trajectories.

Use d2 first in every tournament so paired differences share that reference.
Primary replication is d3 minus d2 mean points against frozen V3-A 20M.
Compare d4 and d5 against d2 and subtract the same seed's d3 difference
for exploratory comparisons with d3. All models use the same rotating seats
and deals 1020000–1020999 per lineup. Report individual approximate 95%
t intervals across four training seeds. No multiplicity correction.
Secondary outcomes include V2 and heuristic opponents, win shares, the
10k bank with fixed continuation, rank probes and puzzle rollouts (2,000
samples, seed 800000). Record cost from per-run logs. Use new deals before
promoting a model selected on these results.

## Residual connections

Run from ml/ after the depth sweep, with its local plan and checkpoint
exports present. The current background job already runs both commands.

```sh
.venv/bin/python train_residual.py
.venv/bin/python evaluate_residual.py
```

The runner checks the original depth plan and hashes of 60 plain exports.
Use new paths for any later replication. Training writes checkpoints/residual
and evaluation writes results/residual. Both refuse existing directories.

Compare each depth to its own plain control. Seeds 47–50, 475 V3-A inputs,
width 384, 20M steps, entropy 0.020 down to 0.005 at 10M. In both policy
and value networks, preserve layer 1, add the input of layer 2 to the output
of layer 3 after Tanh, and repeat for layers 4–5 at depth five. At depth
four leave layer 4 plain. No scaling, normalization or extra parameters.
Save 2/5/10/15/20M checkpoints. Run four trainers at once, deepest first.

Primary comparison at each depth is residual minus plain mean match
points at 20M against three frozen V3-A 20M opponents. Replay match seeds
1030000–1030999 with identical seat rotation for every policy and lineup.
Report individual approximate 95% t intervals over four paired seeds,
conditional on these deals. Three depth comparisons are exploratory.
Check secondary win shares, V2 and heuristic lineups, points in 7–10 card
rounds, overtricks, the stored decision bank, 7♥ and 2♠ choices over time,
and rank probes. Match simulations and final puzzle rollouts are separate.
The latter use 2,000 samples and seed 800000 as before.

## Long architecture comparison

From ml/ run `.venv/bin/python train_long.py`, then
`.venv/bin/python evaluate_long.py` once training succeeds. The background
job already chains these commands. Use fresh output paths for any replication.

Train plain 3×384 and residual 5×384 from scratch on seeds 51 and 52.
Retain V3-A inputs, entropy 0.020 to 0.005 by 10M, learning rate 0.0003
to 0.00003 by 20M, then hold both fixed. Save 2/5/10/15/20/30/40/50/60M.
Track puzzles at each milestone. Compare scores against frozen V3-A at
20/30/40/50/60M on the same 1,000 rotating-seat matches (1050000–1050999).

Use the prespecified 60M models for the primary comparison on separate
deals 1060000–1062999. Measure residual minus plain points against frozen
V3-A, reporting each training seed separately. Secondary checks include
V2 and heuristic lineups, win share, rounds with 7–10 cards, overtricks,
bank decisions and puzzle rollouts. Total matches = 20,000 curve + 36,000
final. Intervals cover deal variation per seed. Two training seeds cannot
settle small differences. Prefer plain three if the extra computation
does not deliver a consistent practical advantage. This compares two
complete designs, so differences cannot be attributed to depth alone.

## Single-run speed profile

From ml/ run `.venv/bin/python benchmark_rollout.py results/new-profile.jsonl`
with a fresh output filename. Each case trains an isolated plain 3×384 model
with 475 inputs, one CPU thread and the usual 8,192 transitions per PPO
update. Discard one warmup update then time three more. Snapshots every
8,192 steps get neural opponents into the short test. Schedules are compressed
and the pool has few snapshots. Exclude periodic evaluation and file I/O.
Two seeds use opposite case order. Compare final weight hashes within seed.

- **profile** instruments a baseline run. Opponent time is a subset of
  step_wait, itself part of rollout. Encoding includes agent and opponent
  observations. For non-overlapping estimates divide by rollout + update.
- **base** uses eight environments. **preserve** samples the single legal
  action from its mask, skipping the opponent network while retaining the
  PyTorch draw. **skip** directly selects that action, changing subsequent
  random draws. Both still encode the observation.
- **base32** and **skip32** group learner decisions across 32 environments
  with 256 steps each instead of 8 with 1,024. The game loop remains serial.
  Changed trajectories require separate learning-quality comparisons.

All experimental wrappers are temporary and confined to the benchmark.

## Forced opponent moves

From ml/ run `.venv/bin/python benchmark_forced.py results/new-forced.jsonl`
with an unused output path. Uses the single-run setup above. For eight
environments, disable the shortcut and compare with production in reverse
order across two seeds. Require matching SHA-256 hashes of all policy and
value network weights after one warmup and eight measured updates (73,728
total steps per model). The control disables the optional hook but still
checks for it. The shortcut skips encoding and actor inference for neural
opponents with a single legal action. Stochastic opponents sample the
one-hot mask to retain the same random draw. The learner always collects
the whole transition.

Screen 16, 32 and 64 environments for four measured updates each. Keep
8,192 transitions per PPO update by using 512, 256 and 128 steps per
environment. The last case overrides the trainer's 256-step floor only
in the benchmark. Larger groups change rollout boundaries and random
draw ordering. Throughput measurements alone do not establish strength.

## Environment count comparison

Run `.venv/bin/python train_environments.py` and after success
`.venv/bin/python evaluate_environments.py` from ml/. The one-shot Mac
job already chains these. Reserve checkpoints/env-count and results/env-count.

Pair seeds 55–58 at eight and 32 environments. Train four processes at a
time, 20M steps per run. Both use the production forced opponent shortcut,
475 inputs, plain 3×384, entropy 0.020 → 0.005 by 10M and the original LR
schedule. Hold PPO rollouts at 8,192 decisions (8×1,024 or 32×256).
Checkpoints at 2/5/10/15/20M. Log elapsed times under concurrent load.
Faster jobs can change contention near the end. Compare earlier milestones too.

Use paired deals 1070000–1070999 vs frozen V3-A at 10M, then fresh deals
1080000–1081999 for each of three opponent lineups at 20M (56,000 total
matches). Primary is 32 minus eight mean points against frozen V3-A at 20M.
Inspect four paired seed differences, a descriptive 95% t interval conditional
on the deals, and time saved. Secondary checks include win shares, long rounds,
V2, heuristics, bank decisions and puzzle trajectories. An interval spanning
zero alone cannot establish equal strength. Keep eight if material losses
remain plausible. No automatic change of defaults.

Any synthetic export tolerance exception is flagged and requires a second
check with absolute tolerance 2e-5, matching actions on 2,048 legal positions
and maximum probability gap at most 1e-4. Inspect flags before decisions.

## Batched opponent inference

Use `--batch-opponents` with `--n-envs 32` to opt in. During each learner
step, advance tables until a neural opponent needs a choice. Group those
positions by the exact snapshot object, sample one legal action per row
and repeat until all learners can act again or their round is over.
Forced moves use the existing shortcut. Fallback policies, singleton groups
and bidding during automatic reset use the ordinary serial path. Grouping
changes the order of random samples. Test deterministic behavior against
the serial path and evaluate stochastic training separately.

From ml/ run `.venv/bin/python benchmark_opponents.py results/new-batch.jsonl`
with an unused file name. Alternate serial (fast) and batched order on
seeds 59–60. Use 32 environments, plain 3×384 with void inputs and the
forced-move shortcut, one warmup update then ten timed updates. See the
single-run profile for the short schedules. These timings exclude regular
evaluations and do not cover a full 20-snapshot pool.

The background job runs `.venv/bin/python train_opponents.py` followed by
`.venv/bin/python evaluate_opponents.py`. It requires saved env-count
artifacts, checks 20 plain exports and reserves checkpoints/batched and
results/batched. Train seeds 55–58 to 20M, changing only the batching flag
and save paths relative to the saved 32-environment controls. Compare
on shared deals 1090000–1090999 at 10M vs frozen V3-A, then 1100000–1101999
at 20M against each of V3-A, V2 and heuristic lineups. Primary outcome is
20M paired points vs V3-A. Check seed differences, approximate 95% intervals,
long rounds, win shares, decision bank, puzzle retention and export flags.
Earlier controls trained alongside eight-environment workers, so full-run
elapsed times can reflect different CPU contention.

### Multicore simulation

From `ml/`, run each command separately on an otherwise idle machine with fresh output paths.

```sh
.venv/bin/python benchmark_multicore.py results/multicore.jsonl
.venv/bin/python benchmark_multicore.py --full 4 results/multicore-full.jsonl
```

One plain 3×384 learner updates after 32 games × 256 decisions. The default
`--sim-workers 0` runs in process. Positive counts split games into groups.
Workers keep their own rounds and frozen opponents. They synchronize after
each vector step and receive new snapshots before the next step. In-progress
rounds retain their original opponents. Each process uses one Torch thread.
Keep `--batch-opponents` off. Parallel stochastic opponents have separate
random streams, so fixing a seed does not reproduce serial weights.

Run seed 61 in ascending worker order and 62 in reverse. Exclude the first
8,192 steps and report steps per second over rollout collection plus PPO
updates. Wall time also includes setup, warmup, saving and shutdown. The
screen starts fresh, publishes every 8,192 steps and times four updates.
The full-pool check preloads the 2/5/10/15/20M policies for seeds 55–58
from the 32-game study in budget then seed order. It starts the learner
from the last policy with a fresh optimizer, publishes every 100,000 steps
and times twelve updates. This approximates a mature opponent mix.
Both use compressed schedules. Neither measures final playing strength.

#### Paired multicore training at 20M

Run `.venv/bin/python train_multicore.py` once from `ml/` with fresh
`checkpoints/multicore` and `results/multicore` paths. Retrain both arms
with the 32-game environment study settings. Run serial first for 55 and 57,
four workers first for 56 and 58. Record time to milestones and whole
command wall time separately. After training, check ONNX parity at 2, 5, 10,
15 and 20M. Compare on shared V3-A deals at 10M (1,000 matches per model,
seed 1,110,000) and against V3-A, V2 and heuristics at 20M (2,000 per
lineup, seed 1,120,000). Inspect long rounds, probe choices and the
decision bank. Use paired training seeds for uncertainty on fixed deals.

### Plain depth at 60M

Run `.venv/bin/python train_depth60.py` from ml/ with fresh depth60 paths.
Seed 63 runs 3/4/5 and seed 64 reverses the order. Each uses 384 units per
layer, 475 inputs, 32 environments and four workers. Keep current rules,
entropy decay through 10M and learning rate decay through 20M, then hold
both fixed. This tests longer training with the existing schedule. Adding
layers also increases parameter count and computation.

At 2/5/10/15/20/30/40/50/60M, check exports, replay puzzles and compare on
1,000 fixed V3-A matches (seed 1,130,000). After each trio, evaluate 60M
on 3,000 independent matches per lineup (seed 1,140,000), with V3-A as
primary and V2 and heuristic as secondary opponents. Report paired score
and win share, 7–10 card scores, decision bank, rollouts and training time.
Inspect both seeds individually. The intervals reflect deal variation only.

### Comparing outcomes

Report points per match, win share (split tied wins) and bid accuracy
(rounds making the bid) side by side for each model and opponent lineup.
Use the same deals for comparisons. Bid accuracy depends on card play too.
Compare across models within a lineup since the total points available vary.
For an existing study, pass its matched seed reports to the renderer, e.g.
`.venv/bin/python report_metrics.py results/depth60/63.json`. Add the
64.json path once complete. Use one report per seed for the same experiment.

### Opponent card history

Run `.venv/bin/python train_history.py` once from ml/ with fresh checkpoints/history
and results/history paths. For seeds 55–58, reuse the four-worker controls from
the multicore study after checking their plan and 20 ONNX hashes. Train one
3×384 policy per seed on the same schedule, 32 games, four workers, 20M steps.

`--include-history` preserves the 475 V3-A inputs including the aggregate
played set. Append three 52-card binary vectors, left/across/right relative
to the actor, in canonical trump order. Only completed tricks contribute.
The current trick already has seat identity. The new flags reveal neither
order within history nor private cards. Total width 631. The count extension
is excluded. Both first layers grow, adding 119,808 actor plus critic weights
in total. Initialization and sampled games can differ even at matched seeds.

Check ONNX parity and replay puzzles at 2/5/10/15/20M. Compare 1,000 matches
per model against V3-A at 10M (deal seed 1,150,000) and 2,000 per lineup
at 20M (1,160,000) against V3-A, V2 and heuristics. Primary outcome is the
paired mean points change at 20M against V3-A. Report win share, bid accuracy,
7–10 card points and decision-bank diagnostics. Also blank all 156 flags
on the history policy against V3-A at both budgets. This measures sensitivity
to missing inputs. It cannot isolate the causal value of history on its own.
Four training seeds give limited precision. No browser model is changed.

### V4 shared suits

From ml/ run `.venv/bin/python train_v4.py` with fresh checkpoints/v4-suits
and results/v4-suits paths. Reuse the hash-verified multicore workers4
controls (seeds 55–58). Run one new 20M learner at a time, 32 games and
four workers. Match the 475 public inputs, masks, round rewards, learning
rate and entropy schedules. Only the policy architecture and save paths change.

Each actor and critic has its own shared 108→64 tanh suit encoder. Each suit
gets eight 13-rank vectors, a lead flag and three void flags. The 3×384
strategy MLP receives 43 global features, trump's embedding and the sum of
the three side-suit embeddings. The actor uses a linear bid head. A shared
128-unit tanh layer combines each suit with global strategy and a learned
trump offset. A shared head emits 13 scores per suit. The critic sees the
invariant state. The expected symmetry applies to logits up to numerical
precision. Greedy tie breaking can still select different equivalent cards.

Check PyTorch and ONNX symmetry before launch. Check each exported model
for parity at 2/5/10/15/20M. Compare original, V4 and six-way averaged
original on identical deals at 10M (1,000 vs V3-A from 1,180,000) and
20M (2,000 per lineup from 1,190,000). Primary metric is paired match
points vs V3-A at 20M relative to original. Also track win share, exact
bids, long hands, V2, heuristics and the averaged reference. Puzzles and
decision-bank reports cover original and V4. Use training-seed intervals
only after four pairs. Single-run timings include evaluation and may be
sensitive to other workloads. No promotion based solely on early results.

### V4 bidding and play swap

From ml/ run `.venv/bin/python swap_v4.py` with a fresh results/v4-swap
directory path. At 20M, take each of the four frozen seed pairs, check
both model hashes and run all four combinations on 2,000 identical deals
against three frozen V3-A 20M opponents (seed 1,190,000, rotating seats).
Verify the unchanged model results against the V4 study and check that
switching the card player never changes its bidder's bid. This reuses
the original tournament deals for diagnosis. Report the effect of changing
each phase holding the other fixed, and average over the two settings.
Interaction measures how much the switch depends on the other phase.
Intervals in the summary are across four training seeds on shared deals.

### V4 card scoring width

From ml/ run `.venv/bin/python train_card_width.py` with fresh v4-card256
output paths. Only change V4's shared card scoring layer from 128 to 256.
Retain the 64-wide suit encoder, 3×384 strategy layers, PPO schedules and
four workers. Seed 55–58 runs execute sequentially. Verify the saved 20M
study plan and hashes for original and V4. Re-evaluate both and the
six-way original alongside the new candidate on fresh deals at 10M
(1,000 vs V3-A starting at 1,200,000) and 20M (2,000 per lineup from
1,210,000). Primary comparison is paired 20M points vs V3-A relative to
the 128-wide V4. Report win share, bid accuracy, long hands and timing.
The scoring layer combines local suit and strategic information. Changing
it can also affect bidding through gradients into the rest of the actor.

### V4.2 suit encoder width

Run `.venv/bin/python train_suit_width.py` from ml/ with fresh v4-suit128
output directories. Match the four 20M V4.1 jobs, changing only the suit
encoder width from 64 to 128 and the save paths. The actor and critic both
receive larger trump and pooled side-suit representations, expanding the
strategy input from 171 to 299. The hidden layers remain 3×384 and the
card scorer stays at 256. No additional information enters the observation.

Check the hashes of 60 control exports. For seeds 55–58, compare suit128
(V4.2), card256 (V4.1), v4, original and six-way averaged original at 10M
on 1,000 shared V3-A matches starting at 1,230,000 and at 20M on 2,000 per
lineup starting at 1,240,000. Primary outcome is the paired 20M points
difference against V3-A relative to V4.1. Report win share, exact bids,
long hands and training time. Puzzles and the decision bank are diagnostics.
Review uncertainty across all four training seeds before choosing a model.

### V4.3 and V4.4 screen

From ml/ run `.venv/bin/python train_v4_screen.py` with fresh v4-screen
paths. Use the first two V4.1 seeds, 55 and 56, to limit compute. Train
deep then compact for 55, compact then deep for 56. Each runs 20M steps.
Deep (V4.3) adds one 64→64 tanh layer per shared suit encoder before
summation. Compact (V4.4) changes the actor and critic strategy widths from
384 to 256. Each independently retains all other V4.1 settings including
the 256-wide card scorer. The two changes are never combined in this test.

After each pair, check exports and evaluate both alongside original, V4,
V4.1 (card256) and suit-averaged original on shared deals. Use 1,000 V3-A
matches at 10M starting at 1,250,000 and 2,000 matches per opponent lineup
at 20M starting at 1,260,000. Primary comparison is 20M points against
V3-A vs V4.1. Inspect per-seed deltas, win share, bid accuracy, hands 7–10,
diagnostics and time. Treat two seeds as preliminary and use additional
seeds to confirm close or promising results before promotion.

## Endgame lookahead

Run `.venv/bin/python evaluate_lookahead.py --samples 16` or use 64 from the ml directory. Each budget needs an empty results/lookahead-N directory or a new path. Two low-priority workers verify frozen weights against the suit-averaging study. Models 63 and 64 each play the same 400 ten-round matches starting at 1270000, rotating seats against three V3-A 20M players. Each match has separate deal and seat random streams. The first entry, six-way averaging, is the paired reference. The original model is a secondary control. Win share splits ties. Intervals measure variation across deals for each fixed model. Do not pool the two seeds as 800 independent deals.

Bidding uses the averaged model unchanged. With up to three cards left, search only if there is a choice and the bid remains attainable by trick count. Draw uniform legal allocations of unseen cards including the undealt pile, respecting observed voids and trump restrictions. Each legal card gets the same allocations. Finish each branch with the averaged model playing its own future choices and V3-A playing opponents, each using its own perspective. Only the actual player searches again at the next eligible turn. Keep the original choice if tied for most exact bids. This targets expected round points because a made bid has a fixed payoff once bidding is over.

For a future coach, `oh_hell.lookahead.analyze(view, player, opponent, samples, rng)` takes the acting player's perspective and returns exact-bid counts keyed by legal card ID. Divide by samples for estimated make rates. Pass only public history and the player's own hand. Keep model preferences separate from simulated rates. This assumes a known opponent policy for future play and does not infer likely holdings from bids or voluntary card choices. Validate against other opponents before generalizing to human games.

### Full-round timing

Run `.venv/bin/python profile_lookahead.py` in ml with a fresh output path. Two workers each play eight matches starting at 1280000, with one searching seat per match. The [timing records](results/lookahead-full-timing.json) include elapsed time per match and search time per eligible choice. One-card decisions are forced. Summing times up to a card limit approximates shorter searches because changing earlier decisions can change later positions. For a strength comparison, `evaluate_lookahead.py --samples 64 --max-cards 10` uses the original pilot deals and a distinct output directory. Omit the depth flag for the historical three-card setting.

### V4.5 sum plus maximum

Run `.venv/bin/python train_v4_pool.py` from ml with fresh v4-summax paths.
The two 20M jobs copy V4.4 compact settings for seeds 55 and 56. Only
`--suit-max` and output paths change. Both actor and critic append 64
coordinate-wise maxima over the three non-trump embeddings after their sum.
Trump stays separate. The local card path is unchanged. The extra inputs
add 16,384 weights to each first strategy layer, so this screen cannot
separate pooling from increased parameter count.

Use the V4.4 evaluation deals and lineups above. Primary outcome is 20M
points against V3-A versus compact, checked separately for each seed.
Review 10M, win share, exact bids, larger hands, diagnostics and wall time.
The hypothesis is that exposing concentrated suit features helps strategy.
Treat two seeds as preliminary. Existing policies default to sum alone.

### Four-seed pooling comparison

[Extension controller](train_v4_extend.py) waits for the initial V4.5
controller to log completion of seed 56 after evaluation and checks both
training exit codes. For seed 57 train compact then summax, reversing the
order for 58. Run sequentially with the initial 20M settings. Evaluate
after each pair on the same deals as seeds 55 and 56. Reuse frozen V4.1
models and preserve the first two reports. The combined report in
results/v4-pooling-four compares compact against card256 and summax against
compact. Intervals describe variation across four training seeds on fixed
deals. Inspect individual results as well as the means.

### V4.6 and V4.7 strategy width

[Controller](train_v4_strategy.py) trains 192 then 128 for seed 55, reversing
the order for 56. Each 20M run changes actor and critic strategy width only
relative to compact V4.4. Keep sum pooling, encoder width 64 and card scorer
width 256. Use the V4.4 deals and opponents at 10M and 20M. Compare 20M
points against V3-A to compact for each seed, then review win share, exact
bids, hands 7–10, training minutes and the 10M learning curve. These are
equal-step comparisons. The 384, 256, 192 and 128 variants have 860569,
454041, 299929 and 178585 total trainable parameters respectively, including
the critic. Confirm promising results on additional seeds.

### V4.7 confirmation and V4.8–V4.9 width screen

[Controller](train_v4_narrow.py) trains strategy width 128 on seeds 57
and 58, then 96 and 64 on 55 with reversed order on 56. Use 20M steps,
a shared 64-wide suit encoder, sum pooling, 256-wide card scorer and the
V4.4 deals. Confirm 128 against 256 across four seeds. Independently
compare 96 and 64 against 128 on seeds 55 and 56. Use points against
V3-A as primary outcome, then win share, exact bids, long hands, time
and diagnostics. Two seeds give preliminary evidence only.

### V4.10–V4.12 card scorer widths

[Controller](train_v4_scorer.py) trains scorers of width 128, 384 and 512
on seed 55 and reverses the order on 56. Reuse verified V4.8 checkpoints
for the 256 control. In this report card256 means V4.8 with 96-wide strategy.
Keep one shared 64-wide suit layer, sum pooling and three 96-wide strategy
layers fixed. Compare 20M points versus V3-A first, then win share, exact
bids, large hands, time and diagnostic decisions. Use the V4.8 evaluation
deals at 10M and 20M. This two-seed screen tests width only. A separate
depth study could compare one layer against two with similar parameter counts.

## Modern opponent panel

[Reader-friendly pilot](results/panel-v48/README.md) · [Tactical examples](results/panel-bank-v1/README.md)

Run from ml, using a fresh output folder. For another comparison append
`--pair candidate.onnx control.onnx` once per matched pair of training seeds.
The default pilot compares V4.8 versus plain three, both 20M, on seeds 55 and
56. All models choose greedily from legal actions using player perspectives.

```sh
.venv/bin/python evaluate_panel.py --output results/panel-new --deals 480
```

Each pair uses the same 480 match seeds from 1310000, one ten-round
match per model and deal per lineup. Seats cycle through all 24 arrangements.
Historical tournaments still track V2, heuristic and V3-A. The additional
tables are as follows.

| Table | Other players |
|---|---|
| V3-A | Three frozen V3-A 20M agents |
| Plain 60M | Three plain 3×384 agents, seed 63 |
| Averaged 60M | Three six-way suit-averaged 3×384 agents, seed 64 |
| V4.8 | Three 96-wide V4.8 agents, seed 58 at 20M |
| Mixed | Averaged 60M, V4.8 and heuristic |
| Direct | A and B play together with averaged 60M and V4.8. Replay the deal with A and B swapped, then average both results. |

A candidate that matches a panel opponent has a self-play comparison.
The pilot avoids identical checkpoints. The 25% win-share benchmark assumes
four evenly matched players. Margin is points minus the other three players'
mean points. Exact bids depend on bidding and subsequent play. The JSON
also includes average bid, going over and under, and points from 7–10 cards.
Use the per-pair JSONL to examine individual seeds. Intervals use deal-level
differences after averaging pairs and swapped seats. The 480 deals repeat
across lineups. Do not count them as independent replications. Results
are conditional on the selected models and deals. Keep point comparisons
within lineups. Use the score, margin and win-share differences together.

Use this panel for exploration. Before promoting a winner, freeze the
shortlist and preselect fresh deals with `--start` and a larger multiple
of 24, e.g. 2400. Reserve previously unused opponent combinations for that
review (e.g. mixed 4- and 5-layer 60M policies). The pilot has no independent
promotion result. Keep evaluation opponents separate from future training
pools or replace them with independent controls if they enter training.

### Tactical review

```sh
.venv/bin/python evaluate_panel_bank.py results/panel-new-bank
.venv/bin/python review_panel_bank.py --bank results/panel-new-bank --out results/panel-new-bank/README
```

For routine checks reuse the frozen bank with `review_panel_bank.py --out
results/new-review --model label path.onnx`. Repeat --model for each policy.
The original discovery60 screen remains available for historical comparison.
Its 24 selected mistakes are separate from the broader 10,000 positions.

The new bank contains 400 non-forced 2–4 card decisions from each of three
self-play sources (plain three and V4.8 seed 55 at 20M and averaged 60M seed
64). Positions within a game are correlated. Screen all legal alternatives
on 16 common hidden hands with plain 60M continuation. For each source pick
up to four largest positive gaps from distinct games. Test the nominated
moves on 512 fresh legal allocations per position per continuation, using
plain 60M seed 63 and V4.8 seed 58 separately for all subsequent moves.
Require a one-sided paired sign test below .05 after Bonferroni correction
for all nominated comparisons under both policies. This estimates sensitivity
to future play under uniform legal deals. It does not model bids as evidence
about holdings. Selection favors large gaps. Use these as tactical examples,
never as estimates of error frequency or an overall ranking. Generate fresh
positions for later generations in separate folders.

## Training diagnostics

Open [diagnostics.html](diagnostics.html) locally in a browser. The embedded
[example](results/diagnostics-demo/gradients.jsonl) shows a short V4.8 run. Use
**Open JSONL file** to inspect another run. Reload the file to see later
samples. Move the slider or click a chart to select an update. The hand
size filter applies to the two choice charts. A dash means no unforced
choices in that group. No data leaves the browser.

New trainer processes write `model.diagnostics.jsonl` beside `model.zip`,
choosing a numbered log if necessary. The default captures the first and
last optimizer updates and the update crossing each 100,000-step boundary.
Use `--diagnostics-every 0` to disable or `--diagnostics-every 8192` to
inspect every update at the standard rollout size. Each row samples one
rollout and its optimization, not the entire period since the prior row.
Time starts at logger creation and includes evaluations. The first row
stores the run settings. Missing or undefined PPO metrics are null.

| Measurement | Interpretation |
|---|---|
| Top probability | Average probability assigned to the favorite legal action before optimization. It measures preference, never bid success. |
| Relative entropy | Entropy in nats divided by log of legal choice count per decision. Zero means a single choice dominates. One means uniform. Bid and play are separated by starting hand size. Both exclude forced actions from means but count all decisions. |
| Approximate KL and clip fraction | The installed PPO implementation reports policy movement in the last epoch and the fraction of probability ratios outside the clipping band over training minibatches. Compare spikes with changes in evaluation performance. |
| Explained variance and value loss | Pre-update critic tracking of rollout targets and mean squared error during optimization. Targets include bootstrapping. A negative explained variance means residual variance exceeds target variance. |
| Gradient norm and fraction near limit | Mean total norm immediately after clipping and fraction of optimizer steps at least 99.9% of the cap. Original gradient size cannot be inferred after clipping. |
| Learning rate, entropy coefficient, policy gradient loss and clip range | Training settings and objective for that update. The entropy coefficient controls the incentive to explore. Relative entropy measures actual behavior. |

Reproduce the demonstration from ml in a fresh save directory using
`.venv/bin/python train.py --suit-policy --net-width 96 --net-depth 3 --card-width 256 --n-envs 32 --seed 55 --timesteps 163840 --initial-entropy 0.02 --entropy-decay-steps 81920 --ent-coef 0.005 --diagnostics-every 8192 --eval-rounds 10 --save-path checkpoints/diagnostics-demo/model.zip`.
This uses in-process simulation and compressed schedules. Use routine
tournaments to assess playing strength. Diagnostics alone cannot establish
why an individual move changed.

### Gradient diagnostics

New trainer processes record the following for every sampled PPO update.
Each reported mean covers the optimizer steps in that update (normally
96), with equal weight per minibatch. The gradient hooks assume one
backward pass per Adam step and disjoint actor and critic weights, as
used by the current plain, residual and suit models. The critic norm
already includes PPO's value-loss coefficient. Results describe the
training objective on those minibatches, not move quality.

| JSON fields | Reading |
|---|---|
| `actor_grad_norm`, `critic_grad_norm` | Mean L2 gradient length before clipping, including each network's output layers. |
| `grad_norm_before_clip`, `grad_norm_p95`, `grad_norm_max` | Combined pre-clip mean, 95th percentile and maximum. These distinguish typical pressure from rare spikes. |
| `grad_over_limit`, `actor_under_joint_over` | Fractions of all optimizer steps above the cap and above it while the actor alone was within it. Neither measures the effect of changing the optimizer. |
| `grad_scale` | Mean of post-clip norm divided by pre-clip norm per step. Zero gradients count as fully retained. A scale of 0.8 means a mean reduction of 20%. |
| `actor_update_norm`, `critic_update_norm`, `update_norm` | Mean L2 distance between parameters immediately before and after each optimizer step, including Adam's history. Compare within the same architecture and account for learning rate. |
| `optimizer_steps` | Number of observed optimizer steps for the sampled rollout. |

Each joint length is computed before averaging. The two branch means
cannot be combined to reconstruct that average. Norms after clipping and
the old near-limit indicator remain available. The dashboard hides new
charts for [older logs](results/diagnostics-demo/sample.jsonl) that lack
the measurements. Only sampled updates incur the parameter-copy cost.

### Card scorer depth

[Controller](train_scorer_depth.py) · [Local run](checkpoints/v4-scorer-depth/plan.json). Test whether additional nonlinear transformations of each suit and strategic context improve card selection at a fixed approximate parameter budget. d1 is a fresh V4.8 control (256, 44,813 scorer parameters), d2 uses 140×2 (44,253), d3 uses 112×3 (44,925). Counts include trump bias and rank outputs. Each extra linear and tanh layer shares weights across suits. Width changes with depth, so interpret results as comparisons at similar capacity. Compute time may differ.

Train 20M steps per configuration on seeds 55 and 56 in reversed order. Keep the 64-wide suit encoder, summed side suits, 96×3 strategy and PPO settings. Use the historical tournaments, tactical review and modern panels on 480 deals starting at 1,320,000 against the same-seed d1. Compare both seeds before promoting a candidate. Gradient telemetry is observational. Any proposed clipping change needs a separate controlled experiment.

### Compact suit encoder screen

[Controller](train_encoder_screen.py) · [Frozen strategy baseline](results/v4-strategy-depth/README.md) · [Local plan](checkpoints/v4-encoder-screen/plan.json). Test whether narrowing the suit representation preserves strength and whether a second layer helps at either width. Both actor and critic encoders change. Width also changes the number of downstream inputs. Hold sum pooling, 96×2 strategy, single 256 scorer and PPO settings fixed.

Run 48, 48×2, 32, 32×2 sequentially on seeds 55 and 56 at 20M steps, roughly 7–8 hours total. Compare each with e64 on matched historical tournaments, the 480-deal panel starting at 1,340,000 with V4.8 opponent seed 58, and tactical cases. Review diagnostic traces and wall time. Panels directly pair each variant with e64 only. Compare depth within width on common opponent tables. Confirm promising changes on additional seeds.

### Encoder confirmation and lower widths

[Controller](train_encoder_confirm.py). After the previous screen completes, use 20M steps each and the existing 96×2 strategy and 256 scorer settings. First replicate single-layer 32 on seeds 57/58 against frozen 64. Then compare 24, 16, 24×24 and 16×16 against 32 on seeds 55/56. The extra layer tests whether processing each suit twice helps when the output representation is narrow. Both actor and critic use the selected encoder. Compare points, margins, win share, exact bids, elapsed time, tactical choices and gradient traces.

Historical tournaments use matched deals. Modern panels start at 1,350,000 with 480 deals per lineup. Pair 32 versus 64 on confirmation seeds with opponent seed 56. Use opponent seed 58 for the four-seed 32 versus plain 384×3 comparison, each narrower variant versus 32, and each deeper variant versus its single-layer counterpart. All candidates are A. Separate deal uncertainty from training-seed variation. Reserve new seeds to verify any lower-width winner.

### V4 learning rate after 10M

[Controller](train_lr_tail.py) · [Local plan](checkpoints/v4-lr-tail/plan.json). Compare learning rate schedules with all other e12 settings fixed. The linear control uses [55 and 56](results/v4-encoder-boundary/e12/README.md) and [57 and 58](results/v4-encoder-final/e12/README.md). Replay full runs because saved checkpoints lack the simulation workers and opponent pool. Check policy tensors and Adam state against the same seed at the 10M milestone, saved before the first update crossing 10M. A mismatch limits attribution. Review diagnostics for actual rates at PPO update boundaries.

| Schedule | Start | 10M | 15M | 20M |
|---|---:|---:|---:|---:|
| Linear | 0.00030 | 0.000165 | 0.0000975 | 0.00003 |
| Moderate | 0.00030 | 0.000165 | 0.0001325 | 0.00010 |
| Hold | 0.00030 | 0.000165 | 0.000165 | 0.000165 |
| Accelerated | 0.00030 | 0.000165 | 0.00003 | 0.00003 |

Interpolate linearly between milestones. Compare 10M to 20M gains against V3-A, final tournaments and each schedule against linear on 480 new paired deals per lineup starting at 1,380,000. Report points, win share, exact bids and tactical regressions by seed alongside policy movement and clipping. Test a leading schedule at a longer horizon before adopting it for extended training.

### Bid coverage

Tournament JSON includes `bids_by_size`. Panel pair JSON includes `bids[panel][side][hand_size]`. Each contains `counts` and `made` arrays indexed by bid, including zeroes. Exact counts refer to the focal model making its own bid. Each direct deal contributes both seats separately. The panel README pools lineups within each pair and flags absent bids of three, four or five on 8–10 cards. Repeated deals are correlated. A missing bid calls for a closer look at hand strength and sample size.

During training, each sampled rollout's `bid.by_size` contains `sampled_counts` from the actual actions, `greedy_counts` from the most likely legal actions and `mean_probabilities` from the pre-update policy. Arrays start at bid zero. These diagnostics consume no additional training randomness. Old reports have no such fields.
