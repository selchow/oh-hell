# Matched entropy study · 20M steps

Fixed 0.005 vs 0.020 annealed to 0.005 by 10M. Entries show annealed minus fixed points per match on 1,000 shared deals per lineup, seeds 960000–960999. Puzzle columns show fixed / annealed. The 35 variants change the club and spade ranks from 2 to 7, excluding the original 3♣ and 5♠. Seed 42 prompted the study and is exploratory.

| Seed | Heuristic | V2 | V3-A | Middle trump choice | Variants leading 7♥ | Ace puzzle |
|---|---:|---:|---:|---|---:|---|
| [42](42-tournament.json) · [puzzles](42-scenarios.json) | +2.738 | +1.040 | +1.168 | 5S / 7H | 0 / 35 | AH / 2S |
| [43](43-tournament.json) · [puzzles](43-scenarios.json) | +0.685 | +0.491 | +0.799 | 3C / 3C | 0 / 0 | 2S / 2S |
| [44](44-tournament.json) · [puzzles](44-scenarios.json) | -0.676 | +0.336 | -0.628 | 3C / 3C | 0 / 0 | AH / AH |
| [45](45-tournament.json) · [puzzles](45-scenarios.json) | +0.254 | -0.368 | +0.027 | 3C / 3C | 0 / 0 | AH / 2S |
| [46](46-tournament.json) · [puzzles](46-scenarios.json) | +2.587 | +1.799 | +0.630 | 3C / 7H | 0 / 35 | AH / AH |

## New seeds 43–46

Average paired effects with approximate 95% t intervals across training seeds, conditional on these deals. The small number of pairs makes estimates imprecise.

- heuristic +0.713 points [-1.47, +2.90]
- v2 +0.565 points [-0.87, +2.00]
- v3a-20m +0.207 points [-0.82, +1.24]

## All five seeds

Average paired effects with approximate 95% t intervals across training seeds, conditional on these deals. The small number of pairs makes estimates imprecise.

- heuristic +1.118 points [-0.74, +2.97]
- v2 +0.660 points [-0.35, +1.67]
- v3a-20m +0.399 points [-0.48, +1.28]
