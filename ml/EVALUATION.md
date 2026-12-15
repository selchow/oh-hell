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
