# Higher bids on strong hands

[Evaluator](../../evaluate_high_bids.py) · [Estimates and model hashes](summary.json)

Use the four saved V4 control policies (20M, seeds 55–58). Count trumps plus off-suit aces, counting each card once. No hidden cards enter the decision. The higher-bid rule applies only to 8–10 cards. Bid four with five counted cards, five with six or more, otherwise keep the policy bid. The original card player continues with its new target. All opponents react to the bid. Default rules, greedy actions.

## Discovery

[Screen](screen.jsonl) · Seed 56 opens against three V4.8 agents. For each size and count group, draw 60 random hands with a visible upcard. Compare bids on 16 identical unseen-card allocations per hand. The 540 hands deliberately overrepresent strong holdings. Use these pooled means to choose a rule, not to estimate its population benefit.

| Count | Bid 2 | Bid 3 | Bid 4 | Bid 5 |
|---|---:|---:|---:|---:|
| 4 | 5.67 | 7.48 | 6.30 | 3.08 |
| 5 | 3.32 | 6.67 | 8.44 | 5.94 |
| 6+ | 1.10 | 3.88 | 7.26 | 8.83 |

[Examples](examples.json) reuse the first ten-card hand in each group with 1,000 new allocations each. Rows store card IDs, the upcard, preferred bid and trick totals by forced bid. With 4♣ up and 5♣ 10♣ Q♣ K♣ 6♦ A♦ 4♥ 7♥ 10♠ A♠, exact rates for bids 2–5 were 3.6%, 24.7%, 50.3% and 63.7%. One example cannot establish an optimal bid.

## Independent opening deals

[Validation](validation.jsonl) · 20,000 uniform deals per size, rotating control models. No opening bid exceeded three. Of 4,555 qualifying hands, 4,545 received bid three and ten received bid two. Each block stores all bid counts and qualifying rows [deal seed, model seed, count, original bid, replacement, tricks by opponent lineup in original/replacement order]. The same hidden cards are used throughout each comparison.

| Opponents | Count | Deals | Make before → after | Points before → after |
|---|---|---:|---:|---:|
| V4.8 | 5 | 3,682 | 48.7% → 57.0% | 6.33 → 7.98 |
| V4.8 | 6+ | 873 | 29.9% → 54.3% | 3.89 → 8.14 |
| Plain 60M | 5 | 3,682 | 51.9% → 58.9% | 6.75 → 8.24 |
| Plain 60M | 6+ | 873 | 30.9% → 54.1% | 4.02 → 8.11 |

The rule triggered on 3.95%, 7.35% and 11.48% of 8-, 9- and 10-card openings. The summary's contribution divides the score gain by 20,000, so totals represent the sum over three opening rounds.

## Full matches

[Paired matches](matches.jsonl) · Seeds 1,900,000–1,907,999 versus three V4.8 agents. Rotate seats and model seeds. Apply the fixed rule in every bidding position. Store only triggered matches as [seed, affected sizes and zero-based bidding positions, control, override]. Each result gives score, tie-split win share, exact count and first three bids. The remaining 6,255 matches have zero paired differences by construction. Trigger selection checked against the match engine for all seeds.

Across 8,000 matches the mean changes were +0.586 ± 0.101 points, +0.794 ± 0.396 percentage points win share and +0.325 ± 0.073 percentage points exact bids. Points by model seed improved by 0.593, 0.661, 0.607 and 0.485. Approximate 95% paired intervals quantify deal variation for fixed models and opponents. They do not include training variability. No evidence here establishes that this rule is optimal or that other architectures share this behavior.

To reproduce from ml with the frozen checkpoints available, change OUT to an unused directory and run `.venv/bin/python evaluate_high_bids.py`.
