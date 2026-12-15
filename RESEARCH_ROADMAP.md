# Oh Hell research roadmap

[Experiment log](EXPERIMENT_LOG.md) · [Project context](PROJECT_CONTEXT.md) · [Evaluation methods](ml/EVALUATION.md)

**Current priority · Choose a strong baseline architecture.** Every feature, reward and training comparison depends on it. Keep V3-A 20M as the frozen benchmark and V2 as the browser default while we investigate.

## Running · How much depth helps?

The [first architecture study](ml/results/architecture/README.md) gave us a reason to replicate. All four three-layer policies chose the 7♥ lead, but the average score gain against V3-A was small and uncertain. One explanation is that depth helps combine bid, trick and trump information. Another is that the policies learned a broad preference for shedding trump that fails in other hands.

- **Design.** Train 2, 3, 4 and 5 hidden layers in both policy and value networks, each 384 units wide. Use fresh seeds 47–50, 475 V3-A inputs, the same annealed entropy schedule and 20M steps each. Keep rollouts out of training.
- **Cost.** 16 runs, 320M steps, four concurrent trainers, 80 checkpoint exports and 48,000 evaluation matches. Budget roughly half a day on the current Mac, subject to deeper networks' throughput. Equal steps can cost different amounts of time.
- **Primary question.** Does the three-layer gain in mean match points against three frozen V3-A bots replicate against a freshly trained two-layer baseline? Compare four and five layers to both two and three. Treat the search for the best depth as exploratory.
- **Checks.** Examine paired differences by training seed, win share, other opponents, the decision bank and puzzle retention at five milestones. Record wall time. [Protocol and commands](ml/EVALUATION.md#depth-sweep).
- **Decision.** Favor the smallest model with reproducible gains across seeds and acceptable training and inference costs. If estimates overlap materially, spend the next budget on fresh pairs for the closest contenders. Keep an independent set of deals for confirmation before promotion.

## Order of work

| Priority | Question and proposed experiment | Dependency and rough cost |
|---|---|---|
| 1 · Architecture | Finish the depth sweep. If deeper plain networks plateau or regress, test residual connections at a matched depth. Consider a shared per-card encoder if rank and suit generalization remains weak. | Depth results first. A two-arm replication with four seeds costs 160M steps at today's budget. |
| 2 · Training efficiency | Profile game simulation, observations, policy inference and PPO updates separately. Compare batching or parallel environments with the current single-run speed. Consider compiled code for a measured bottleneck. | Benchmark the chosen network. Start with short runs and verify legality, policy parity where applicable, and learning curves before a full study. |
| 3 · Richer information | Does remembering who played each card beat the current played-card set? Add public player attribution first, then test ordered history, opponent modeling, hidden-card inference and lookahead separately. | Stable architecture and an information-leakage test. Budget one matched comparison per change. Measure extra inference time for search. |
| 4 · Customizable rules | Can one policy play both the current game and a variant restricting the dealer's bid? Pass the rule explicitly and mask illegal bids. Evaluate each variant separately against specialist policies. | Specify the restriction and test engine, replay and browser parity first. Budget a mixed-rule policy and two specialists per seed. |
| 5 · Match-aware strategy | Do standings change when to take risks or deny opponents tricks? Add scores and rounds remaining, then compare round points with a match-winning objective. | Requires full-match training and reliable tie handling. Pilot before estimating cost. Promote tie-adjusted win share to the primary measure for this question. |

## Work that spans the roadmap

**Training methodology.** Revisit learning rates, entropy schedules, self-play opponent pools, curriculum and reward design against the selected baseline. Change one factor per comparison. Use naturally occurring positions to diagnose mistakes without awarding bonuses for specific moves.

**Evaluation and analysis.** Keep a frozen opponent ladder and report uncertainty across training seeds as well as deals. Track model rankings, failure types and how far small endgames fall below an exact or simulated best play. The next diagnostic is a held-out set of matched hands where shedding trump helps in some and hurts in others. Vary bid pressure, known voids and remaining high cards. Confirm alternatives on fresh legal deals before scoring models.

**Engineering.** Track steps per second for one run and total throughput for a batch separately. Speed up evaluation, preserve reproducible seeds and hashes, and keep Python, ONNX and browser choices aligned. Coach Mode can eventually show simulated outcomes alongside policy preferences.

When a study closes, add its result and uncertainty to the [experiment log](EXPERIMENT_LOG.md), retain raw evidence, and update the active question here.
