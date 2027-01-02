# Oh Hell research roadmap

[Experiment log](EXPERIMENT_LOG.md) · [Project context](PROJECT_CONTEXT.md) · [Evaluation methods](ml/EVALUATION.md)

**Architecture · [Screen complete](ml/results/v4-encoder-final/README.md).** V4 baseline selected on December 28. Keep the 12-wide encoder, sum pooling, 96×2 strategy and single 256 scorer fixed. Retain 8 for comparison.

**Simulation · [Search depth complete](ml/results/search-depth-64/README.md).** No clear gain at 64 samples. Replay changed moves with independent samples and compare small versus large estimated advantages before testing selective overrides on fresh deals. Keep Deep Coach separate.

**Evaluation · [Modern panel](ml/EVALUATION.md#modern-opponent-panel).** Include the stronger, mixed and direct tables in architecture comparisons. Refresh tactical sources as models evolve. Reserve fresh deals and unused opponent lineups for promotion before changing training opponents.

## Research process and next experiments

[Common bidder test](ml/results/shared-bids/README.md) completed against V4.8. Repeat with more lineups before ranking card players. To localize lost bidding exploration compare matched early checkpoints across strategy and encoder sizes.

[Legacy bidding comparison](EXPERIMENT_LOG.md#legacy-opening-bids) motivates tracking bids four and five separately. Compare matched training seeds and settings before attributing differences to architecture.

1. **Inspect learning alongside strength.** [Training diagnostics](ml/EVALUATION.md#training-diagnostics) are available for new runs. Track exploration by phase and hand size, critic quality, policy changes and gradient clipping. Compare [pre-clip norms, joint scaling and Adam steps](ml/EVALUATION.md#gradient-diagnostics) near tactical regressions. The [late V4.8 traces](ml/results/v4-scorer-depth/gradients.md) show actor-dominated clipping. Separate limits have lower priority unless a controlled test suggests benefit.
2. **Separate bidding and playing.** Cross the original and V4 bidders with both card players on identical deals. Also assign the same legal bids, then perturb by one where legal. Compare exact bids, points and over/under rates by hand size. Check for strategies that depend on the model's own bidder before adding a bidding layer.
3. **Hold architecture fixed.** Compare training changes at equal steps and track wall time. Revisit width if richer inputs or long training change the tradeoff.
4. **Tune PPO on a stable baseline.** Start with learning rate and epoch count. Then vary final entropy, batch size and GAE lambda separately. Track policy movement and throughput. Before adding diverse self-play opponents, reserve independent opponents and deals for evaluation.
5. **Compare learning curves.** Take two or three finalists to longer budgets. Report both equal steps and equal elapsed time on comparable hardware loads. Keep schedules explicit. Check whether a slower learner overtakes the screening winner.
6. **Improve hidden-hand estimates.** Test whether weighting legal samples by observed bids and voluntary plays improves prediction on unseen games. Recheck tactical conclusions across multiple continuation policies before using search to override moves.
7. **Study human play when available.** Offer opt-in local game review and replay positions where people and models disagree. Keep personal histories out of Git. Use small samples to find cases for investigation.

### PPO learning rate and epochs

[Second-half](EXPERIMENT_LOG.md#ppo-learning-rate-after-10m) and [initial-rate](EXPERIMENT_LOG.md#ppo-initial-learning-rate) studies complete. Keep linear 0.00030 to 0.00003 at 20M. [Epoch study complete](EXPERIMENT_LOG.md#ppo-epochs). Keep six passes at 20M. If revisiting four epochs, compare at equal elapsed time on new seeds.

### Late exploration

[Screen](EXPERIMENT_LOG.md#late-entropy-taper) and [confirmation](EXPERIMENT_LOG.md#entropy-confirmation) complete. Retain 0.005 after 10M. The confidence increase repeated but the strength gain reversed.

### PPO minibatch size

[Study complete](EXPERIMENT_LOG.md#ppo-minibatches). Keep 512 at six epochs. [Interaction complete](EXPERIMENT_LOG.md#epoch-and-minibatch-interaction). Smaller batches helped more at four epochs in these four seeds. Four passes at 256 are a faster candidate for screening, with a small average strength loss and substantial seed variation.

### GAE lambda and gradient cap

[Studies complete](EXPERIMENT_LOG.md#gae-lambda-and-gradient-clipping). Keep lambda 0.95 and cap 0.5. [Seed 56 review complete](ml/results/v4-seed56/README.md). [Higher bids helped](ml/results/v4-high-bids/README.md) with the existing player. The current study varies exploration for bidding alone while holding play entropy fixed. Check high bid coverage, make rates, weak-hand regressions and overall score against fresh deals and opponents. Keep the override as an evaluation reference. [Bid histograms implemented](ml/EVALUATION.md#bid-coverage).

### Bidding entropy (early complete, longer taper running)

[Early result](EXPERIMENT_LOG.md#early-bidding-entropy). One 0.08 seed learned four and retained it. No final five. Compare the longer taper with the same seeds and deals before changing defaults.

[Two matched screens](ml/train_bid_entropy.py) compare initial bid coefficients 0.02, 0.04 and 0.08 crossed with 10M and 20M linear tapers to 0.005. Reuse the saved 0.02/10M control. Seeds 55 and 56 each train to 20M. The hypothesis is that higher early exploration or a longer taper keeps larger bids available while play improves. Check sampled and greedy coverage early. Compare final points, exact bids, win share and unnecessary high bids on weak hands. A fresh paired replication of 0.90 versus 0.95 would test whether the three small wins recur and how often large losses occur. Keep seed 56 in the original estimate.

### Dedicated bidding layer and reference bids

After the entropy queue, compare the current linear bidder with one 64-unit hidden layer after the shared strategic state. Cross with baseline and elevated bidding entropy, reusing compatible controls on seeds 55 and 56. Keep the card scorer, critic, normal deals and reward fixed. Match initialization of shared layers where possible. Track sampled and greedy coverage early, then compare points, make rates, win share and shared-bid play on fresh deals. Replicate promising results on new seeds.

Optional, deferred idea for a separate paired bidding diagnostic against V4.8. Use 1,000 ordinary match seeds for hands 5–10 and 500 extra strong positions (8–10 cards, at least six trumps plus off-suit aces combined). Compare legal offsets ±1 and ±2 to the chosen bid with identical hidden hands and the model’s own card play. Keep ordinary and targeted estimates separate. Pair each offset on eligible deals, report uncertainty by deal and avoid picking a winner after seeing hidden outcomes. Check that it recovers the known blind spot on fresh deals before adding it to routine evaluation. Larger validation runs can follow promising signals.

Build an evaluation-only opening bid benchmark before training a teacher. Stratify ordinary and strong hands, reserve unseen deals and evaluate legal bids on matched hidden deals using only public information and the bidder's cards. Use a frozen card player and opponents for comparability, then test key disagreements with the candidate's own player. Select the reference bid and measure its advantage on independent draws. Report expected points forgone with uncertainty and natural-frequency weighting. A later standalone bidding model could predict each bid’s expected score from simulations and be validated against independent rollouts. Separately test oversampling legitimate strong deals without prescribing bids.

### Critic size and depth

After choosing the actor architecture, test whether a different critic helps it learn faster or play better. Keep training the actor with the same architecture, initialization per seed, opponents and PPO settings. Vary only the critic strategy layers. Start with 96×3, then compare 64×3, 192×3 and 96×4. Keep the critic suit encoder fixed. Screen on two matched seeds at 20M steps each and reuse compatible controls. Confirm promising results on fresh seeds.

Judge by actor points, margin, win share and exact bids on the modern panel at equal steps and comparable elapsed time. Use explained variance, value loss, actor and critic gradient norms, joint clipping and actual weight changes to explain differences. Better value predictions alone do not justify a change. A separate follow-up could compare against full-round policy gradients without a learned critic to measure the value of prediction versus its training cost.

### Probe the suit encoder

Later, freeze matched 16-, 32- and 64-wide actor encoders. On the same player-visible positions, train simple linear probes to recover held and played ranks, known voids, highest outstanding card and counts of higher cards still out. Compare exact card recovery with strategic properties. Test on unseen deals, splitting by deal before extracting suits. Report by hand size and trump status, with frequency and frozen random-encoder controls. Compare a small nonlinear probe if linear recovery is poor.

Hypothesis: narrower encoders may retain useful rank relationships even when individual cards are harder to recover. Probe accuracy measures what a decoder can extract. Test whether the policy relies on that information separately, using matched legal positions and changes in action probabilities.

### Model selection

Screen on two matched training seeds and confirm promising changes on additional seeds. Freeze finalists before evaluating on fresh deals and unused opponent combinations. Keep the strongest established player distinct from the current research baseline. Record cost, uncertainty, failure cases and decisions in the experiment log. The heuristic star in the training log is a progress marker. Use fixed milestones for study comparisons.

## Prior studies and training setup

The [60M study](ml/results/long60/README.md) favored plain three over residual five on both seeds at all five measured budgets against V3-A. Plain three took about 23% less elapsed time. Keep it as the working architecture. Before promoting a model compare with the older two-layer 60M on the same deals.

- [Short profile](ml/results/rollout-profile.jsonl) found opponent decisions took 40% of measured time. [Forced opponent shortcut](ml/results/forced.jsonl) enabled after matching final weights in two short runs. [32 environments](ml/results/env-count/README.md) saved 12.4% training time with no observed average strength loss across four seed pairs. Use 32 explicitly for future speed experiments. Keep eight for historical controls. [Snapshot batching](ml/results/batched/README.md) saved only 1.2% in concurrent runs and had inconclusive score changes. Pause opponent batching.
- [Multicore screen](ml/results/multicore.jsonl) favored four workers on both seeds. [Full pool](ml/results/multicore-full.jsonl) compared four against in-process simulation. [Matched 20M study](ml/results/multicore/README.md) saved 14.3% wall time without a clear score change. Recommend 32 games and four workers for isolated runs. Keep serial defaults for reproduction. Concurrent trainers need separate benchmarking.
- [Plain depth at 60M](ml/results/depth60/comparison.md) favored three layers for overall strength and time. Five learned the two puzzles earlier. The subsequent [opponent history study](ml/results/history-restart1/README.md) kept the 475-input baseline.
- A lower-cost diagnostic is swapping frozen two- and five-layer bidders and card players to isolate where the long-round deficit arises. Keep independent deals for confirmation before promotion.

## Order of work

| Priority | Question and proposed experiment | Dependency and rough cost |
|---|---|---|
| 1 · Architecture | Plain three selected after the 60M comparison. Consider a shared per-card encoder if rank and suit generalization remains weak. | A two-arm replication with four seeds costs 160M steps at today's budget. |
| 2 · Training efficiency | Profile game simulation, observations, policy inference and PPO updates separately. Compare batching or parallel environments with the current single-run speed. Consider compiled code for a measured bottleneck. | Benchmark the chosen network. Start with short runs and verify legality, policy parity where applicable, and learning curves before a full study. |
| 3 · Richer information | Does remembering who played each card beat the current played-card set? Add public player attribution first, then test ordered history, opponent modeling, hidden-card inference and lookahead separately. | Stable architecture and an information-leakage test. Budget one matched comparison per change. Measure extra inference time for search. |
| 4 · Customizable rules | Can one policy play both the current game and a variant restricting the dealer's bid? Pass the rule explicitly and mask illegal bids. Evaluate each variant separately against specialist policies. | Specify the restriction and test engine, replay and browser parity first. Budget a mixed-rule policy and two specialists per seed. |
| 5 · Match-aware strategy | Do standings change when to take risks or deny opponents tricks? Add scores and rounds remaining, then compare round points with a match-winning objective. | Requires full-match training and reliable tie handling. Pilot before estimating cost. Promote tie-adjusted win share to the primary measure for this question. |

## Work that spans the roadmap

**Training methodology.** Revisit learning rates, entropy schedules, self-play opponent pools, curriculum and reward design against the selected baseline. Change one factor per comparison. Use naturally occurring positions to diagnose mistakes without awarding bonuses for specific moves.

**Evaluation and analysis.** Keep a frozen opponent ladder and report uncertainty across training seeds as well as deals. Track model rankings, failure types and how far small endgames fall below an exact or simulated best play. The next diagnostic is a held-out set of matched hands where shedding trump helps in some and hurts in others. Vary bid pressure, known voids and remaining high cards. Confirm alternatives on fresh legal deals before scoring models.

**Engineering.** Track steps per second for one run and total throughput for a batch separately. Speed up evaluation, preserve reproducible seeds and hashes, and keep Python, ONNX and browser choices aligned. Coach Mode can eventually show simulated outcomes alongside policy preferences.

When a study closes, add its result and uncertainty to the [experiment log](EXPERIMENT_LOG.md), retain raw evidence, and update the active question here.


### Future rule variants and depth

The engine supports dealer_hook and must_break_trump. The current observation
tracks whether trump has broken but lacks both rule settings. Test a shared
policy with explicit flags and legal action masks on all four combinations.
Compare depths on the same mix of rules and deals, then compare with specialists
per variant. Include decisions with identical legal actions where an upcoming
restriction changes the value of a play. This separates strategic adaptation
from merely avoiding illegal actions. More depth helping is a hypothesis.

### Reporting and match objectives

Show points per match, win share and bid accuracy together by opponent lineup. Keep the current round score policy as the baseline. A future test could compare it with a standings-aware policy on identical deals, especially late rounds where maximizing expected points and winning may favor different plays. Measure any tradeoff before changing the objective.

### Suit symmetry and shared encoding

[Suit swap diagnostic](ml/results/suit-swap-20m-detail.json) found label sensitivity. [Six-way averaging](ml/results/suit-average-60m/README.md) improved both frozen models against V3-A. V4 tests a shared suit encoder with symmetric pooling and a shared card scorer. Compare against both original and averaged inference at matched budgets. No architecture change adopted.
