# Seed 56 bidder and card player swaps

[Summary](summary.json) · [Opening bids](bids.json) · [Final matches](56-20.json) · [Evaluator](../../evaluate_seed56.py)

Run `.venv/bin/python evaluate_seed56.py` from inside ml with a fresh OUT directory. The runner checks hashes against the original reports. No new training. Each file names the training seed and step in millions. Keys give bidder/card player. Linear is the saved control, gae90 uses lambda 0.90 and cap1 raises the gradient cap to 1.0.

Three frozen V4.8 seed 58 opponents, deterministic play, seats rotate, deal seeds start at 1,490,000. Each match row contains win share followed by ten [bid, tricks, points] triples in ascending hand size. The same first 240 deals are used throughout, with 960 total at seed 56's final checkpoint. The 18,480 match outcomes share deals. Summary comparisons are paired mean differences and approximate 95% half-widths across deals, conditional on these models. Bidder gain compares against using the card player's own bidder. The contribution on threes sums round differences where the replacement bidder chose three, divided by all matches.

| Bidder | Player | Points | Win share | Exact | Points from 7–10 |
|---|---|---:|---:|---:|---:|
| Control | Control | 76.89 | 28.3% | 69.1% | 30.00 |
| Lambda | Lambda | 72.58 | 21.6% | 66.0% | 26.01 |
| Control | Lambda | 76.27 | 27.5% | 68.6% | 29.39 |
| Lambda | Control | 72.15 | 19.6% | 65.7% | 25.65 |
| Cap | Cap | 72.74 | 23.2% | 66.3% | 26.57 |
| Control | Cap | 76.15 | 28.0% | 68.5% | 29.78 |
| Cap | Control | 72.26 | 20.3% | 65.9% | 25.78 |

The separate probe uses 2,000 ten-card opening decisions, seeds 1,500,000 through 1,501,999. Three and four were legal throughout. Counts describe greedy choices. Probability summaries use the masked policy distribution. No claim about optimal bids follows from frequency alone.
