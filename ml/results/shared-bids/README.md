# Identical bids across card players

[Evaluator](../../evaluate_shared_bids.py) · [Summary](summary.json) · [Matches](games.jsonl) · [Checkpoint probes](bid-traces.json)

3,200 new deals starting at seed 2,050,000 against three V4.8 opponents (seed 58). Rotate seats, matched 20M seeds 55–58, plain 60M seeds 63–64 and source of the shared bidder in a balanced design. The same models and deals are reused in both conditions. The shared bidder is plain V3 20M for half the matches and V4 control for half. For 8–10 cards, count trumps and off-suit aces. Override to four at five counted cards and five at six or more. Identical bids for all seats were asserted before comparing play. This is a controlled target, not a claim of optimal bidding.

| Player | Shared points | Shared win share | Shared exact | Own points | Own win share |
|---|---:|---:|---:|---:|---:|
| Plain 384×3 20M | 74.46 | 24.63% | 66.82% | 74.31 | 24.62% |
| Compact V4 20M | 76.78 | 28.88% | 68.78% | 76.40 | 27.97% |
| Plain 384×3 60M | 76.24 | 26.47% | 68.29% | 76.72 | 27.23% |

Summary means run in table order with shared bids first and own bids second. Effects give V4 minus plain as mean and approximate 95% half-width over paired match deals. Training variation and lineup uncertainty are outside these intervals. Long hands are 7–10. Bid rows give count and make rates in shared order. Match records contain deal seed, 20M seed, 60M seed, focal seat, bidder index, rounds and tie-split wins. Each round stores the shared bid, three native bids and six trick totals in summary order. Verified 42 trajectories against play_table.

The separate probe uses 2,000 ten-card opening hands starting at seed 1,500,000. Counts are greedy bids. Confidence is mean top probability and strong_four is mean probability assigned to four on hands with at least five trumps plus off-suit aces combined. Wide is the original suit-based V4 with 384×3 strategy. All 60 checkpoint hashes were checked. Several architecture choices varied together. No individual component was isolated.
