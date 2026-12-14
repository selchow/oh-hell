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
