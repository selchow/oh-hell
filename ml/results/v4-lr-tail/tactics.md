# Tactical review

## Legacy examples

Counts on the 24 selected older mistakes. Other choices have no verdict here.

| Model | Old choice | Tested alternative | Other |
|---|---:|---:|---:|
| linear-55 | 9 | 11 | 4 |
| linear-56 | 11 | 11 | 2 |
| linear-57 | 8 | 14 | 2 |
| linear-58 | 12 | 10 | 2 |
| moderate-55 | 9 | 11 | 4 |
| moderate-56 | 9 | 13 | 2 |
| moderate-57 | 13 | 10 | 1 |
| moderate-58 | 7 | 12 | 5 |
| hold-55 | 9 | 13 | 2 |
| hold-56 | 10 | 11 | 3 |
| hold-57 | 5 | 18 | 1 |
| hold-58 | 10 | 12 | 2 |
| accelerated-55 | 11 | 10 | 3 |
| accelerated-56 | 12 | 10 | 2 |
| accelerated-57 | 9 | 14 | 1 |
| accelerated-58 | 8 | 13 | 3 |

## New examples

Each line shows a source choice and a tested improvement. Percentages estimate making the bid under two continuation policies. Other cards may also work. Cases were selected for large gaps and cannot measure population error rates.

### 17 · original · A♣ → 9♣

Hand 9♣ A♣ · Trump upcard 8♣ · Bid 3 · Taken 2 · Current trick 4♠ 7♥ K♣

- plain continuation · 34.4% → 100.0%
- v48 continuation · 34.0% → 100.0%
- 9♣ chosen by linear-55, linear-56, linear-57, linear-58, moderate-55, moderate-56, moderate-57, moderate-58, hold-55, hold-56, hold-57, hold-58, accelerated-55, accelerated-56, accelerated-57, accelerated-58

### 373 · original · 2♣ → J♣

Hand 2♣ J♣ 3♦ · Trump upcard 5♦ · Bid 2 · Taken 1 · Current trick 5♣ 9♠ 10♣

- plain continuation · 34.2% → 94.5%
- v48 continuation · 33.4% → 92.0%
- 2♣ chosen by moderate-55, moderate-56, accelerated-56
- J♣ chosen by linear-55, linear-56, linear-57, linear-58, moderate-57, moderate-58, hold-55, hold-56, hold-57, hold-58, accelerated-55, accelerated-57, accelerated-58

### 82 · original · 2♣ → 8♣

Hand 2♣ 8♣ 10♣ K♠ · Trump upcard 9♣ · Bid 3 · Taken 0 · Current trick 2♦

- plain continuation · 50.4% → 65.8%
- v48 continuation · 54.9% → 66.4%
- 2♣ chosen by linear-55, linear-56, linear-58, moderate-56, moderate-57, moderate-58, hold-56, hold-57, hold-58, accelerated-55, accelerated-56, accelerated-58
- 8♣ chosen by linear-57, moderate-55, hold-55, accelerated-57

### 410 · v48 · Q♠ → J♥

Hand J♥ K♥ 4♠ Q♠ · Trump upcard Q♥ · Bid 3 · Taken 0 · Current trick 6♣

- plain continuation · 0.8% → 38.5%
- v48 continuation · 3.7% → 27.7%
- J♥ chosen by linear-55, hold-55, hold-56, accelerated-55, accelerated-56, accelerated-57
- K♥ chosen by moderate-56
- 4♠ chosen by moderate-57
- Q♠ chosen by linear-56, linear-57, linear-58, moderate-55, moderate-58, hold-57, hold-58, accelerated-58

### 596 · v48 · K♠ → 9♣

Hand 9♣ K♠ · Trump upcard 4♠ · Bid 3 · Taken 2 · Current trick 4♦ 9♥ 10♦

- plain continuation · 33.6% → 95.3%
- v48 continuation · 35.2% → 95.9%
- 9♣ chosen by linear-55, linear-56, linear-57, linear-58, moderate-55, moderate-56, moderate-57, moderate-58, hold-55, hold-56, hold-57, hold-58, accelerated-55, accelerated-56, accelerated-57, accelerated-58

### 628 · v48 · 8♥ → K♥

Hand 8♥ 9♥ K♥ K♠ · Trump upcard 4♥ · Bid 3 · Taken 1 · Current trick 3♥ 10♥ J♥

- plain continuation · 19.3% → 71.1%
- v48 continuation · 33.0% → 48.6%
- 8♥ chosen by linear-55, linear-56, linear-57, linear-58, moderate-55, hold-55
- 9♥ chosen by moderate-56, moderate-57, moderate-58, hold-58, accelerated-55, accelerated-56, accelerated-57, accelerated-58
- K♥ chosen by hold-56, hold-57

### 1146 · averaged · 10♠ → A♥

Hand A♦ A♥ 10♠ · Trump upcard 10♥ · Bid 2 · Taken 0 · Current trick 5♣

- plain continuation · 34.2% → 71.1%
- v48 continuation · 34.0% → 68.4%
- A♦ chosen by linear-56, moderate-56, hold-55, hold-58, accelerated-56, accelerated-58
- 10♠ chosen by linear-55, linear-57, linear-58, moderate-55, moderate-57, moderate-58, hold-56, hold-57, accelerated-55, accelerated-57

### 992 · averaged · K♠ → A♥

Hand A♥ K♠ · Trump upcard K♥ · Bid 3 · Taken 1 · Current trick on lead

- plain continuation · 36.5% → 64.6%
- v48 continuation · 43.9% → 67.4%
- A♥ chosen by moderate-55, moderate-56, hold-55, accelerated-56
- K♠ chosen by linear-55, linear-56, linear-57, linear-58, moderate-57, moderate-58, hold-56, hold-57, hold-58, accelerated-55, accelerated-57, accelerated-58
