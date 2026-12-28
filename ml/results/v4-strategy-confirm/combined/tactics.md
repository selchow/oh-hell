# Tactical review

## Legacy examples

Counts on the 24 selected older mistakes. Other choices have no verdict here.

| Model | Old choice | Tested alternative | Other |
|---|---:|---:|---:|
| combined-55 | 9 | 14 | 1 |
| combined-56 | 8 | 14 | 2 |
| d1-55 | 8 | 14 | 2 |
| d1-56 | 8 | 14 | 2 |
| strategy2-55 | 8 | 13 | 3 |
| strategy2-56 | 11 | 12 | 1 |
| d2w96-55 | 10 | 10 | 4 |
| d2w96-56 | 7 | 15 | 2 |

## New examples

Each line shows a source choice and a tested improvement. Percentages estimate making the bid under two continuation policies. Other cards may also work. Cases were selected for large gaps and cannot measure population error rates.

### 17 · original · A♣ → 9♣

Hand 9♣ A♣ · Trump upcard 8♣ · Bid 3 · Taken 2 · Current trick 4♠ 7♥ K♣

- plain continuation · 34.4% → 100.0%
- v48 continuation · 34.0% → 100.0%
- 9♣ chosen by combined-55, combined-56, d1-55, d1-56, strategy2-55, strategy2-56, d2w96-55, d2w96-56

### 373 · original · 2♣ → J♣

Hand 2♣ J♣ 3♦ · Trump upcard 5♦ · Bid 2 · Taken 1 · Current trick 5♣ 9♠ 10♣

- plain continuation · 34.2% → 94.5%
- v48 continuation · 33.4% → 92.0%
- J♣ chosen by combined-55, combined-56, d1-55, d1-56, strategy2-55, strategy2-56, d2w96-55, d2w96-56

### 82 · original · 2♣ → 8♣

Hand 2♣ 8♣ 10♣ K♠ · Trump upcard 9♣ · Bid 3 · Taken 0 · Current trick 2♦

- plain continuation · 50.4% → 65.8%
- v48 continuation · 54.9% → 66.4%
- 2♣ chosen by combined-55, d1-55, strategy2-56, d2w96-55
- 8♣ chosen by d1-56, d2w96-56
- 10♣ chosen by strategy2-55
- K♠ chosen by combined-56

### 410 · v48 · Q♠ → J♥

Hand J♥ K♥ 4♠ Q♠ · Trump upcard Q♥ · Bid 3 · Taken 0 · Current trick 6♣

- plain continuation · 0.8% → 38.5%
- v48 continuation · 3.7% → 27.7%
- J♥ chosen by combined-55, strategy2-56, d2w96-56
- 4♠ chosen by combined-56
- Q♠ chosen by d1-55, d1-56, strategy2-55, d2w96-55

### 596 · v48 · K♠ → 9♣

Hand 9♣ K♠ · Trump upcard 4♠ · Bid 3 · Taken 2 · Current trick 4♦ 9♥ 10♦

- plain continuation · 33.6% → 95.3%
- v48 continuation · 35.2% → 95.9%
- 9♣ chosen by d1-56, strategy2-56, d2w96-55, d2w96-56
- K♠ chosen by combined-55, combined-56, d1-55, strategy2-55

### 628 · v48 · 8♥ → K♥

Hand 8♥ 9♥ K♥ K♠ · Trump upcard 4♥ · Bid 3 · Taken 1 · Current trick 3♥ 10♥ J♥

- plain continuation · 19.3% → 71.1%
- v48 continuation · 33.0% → 48.6%
- 8♥ chosen by combined-56, d1-55, d1-56, strategy2-55, strategy2-56
- 9♥ chosen by d2w96-56
- K♥ chosen by combined-55, d2w96-55

### 1146 · averaged · 10♠ → A♥

Hand A♦ A♥ 10♠ · Trump upcard 10♥ · Bid 2 · Taken 0 · Current trick 5♣

- plain continuation · 34.2% → 71.1%
- v48 continuation · 34.0% → 68.4%
- A♦ chosen by combined-55, strategy2-55, d2w96-55
- 10♠ chosen by combined-56, d1-55, d1-56, strategy2-56, d2w96-56

### 992 · averaged · K♠ → A♥

Hand A♥ K♠ · Trump upcard K♥ · Bid 3 · Taken 1 · Current trick on lead

- plain continuation · 36.5% → 64.6%
- v48 continuation · 43.9% → 67.4%
- A♥ chosen by combined-55, d1-55, d1-56, strategy2-55, d2w96-56
- K♠ chosen by combined-56, strategy2-56, d2w96-55
