# Tactical review

## Legacy examples

Counts on the 24 selected older mistakes. Other choices have no verdict here.

| Model | Old choice | Tested alternative | Other |
|---|---:|---:|---:|
| e4b256-55 | 7 | 14 | 3 |
| e6b512-55 | 9 | 11 | 4 |
| e4b512-55 | 7 | 14 | 3 |
| e6b256-55 | 7 | 15 | 2 |
| e4b256-56 | 9 | 11 | 4 |
| e6b512-56 | 11 | 11 | 2 |
| e4b512-56 | 7 | 14 | 3 |
| e6b256-56 | 10 | 10 | 4 |
| e4b256-57 | 11 | 11 | 2 |
| e6b512-57 | 8 | 14 | 2 |
| e4b512-57 | 9 | 12 | 3 |
| e6b256-57 | 8 | 14 | 2 |
| e4b256-58 | 7 | 14 | 3 |
| e6b512-58 | 12 | 10 | 2 |
| e4b512-58 | 10 | 11 | 3 |
| e6b256-58 | 10 | 9 | 5 |

## New examples

Each line shows a source choice and a tested improvement. Percentages estimate making the bid under two continuation policies. Other cards may also work. Cases were selected for large gaps and cannot measure population error rates.

### 17 · original · A♣ → 9♣

Hand 9♣ A♣ · Trump upcard 8♣ · Bid 3 · Taken 2 · Current trick 4♠ 7♥ K♣

- plain continuation · 34.4% → 100.0%
- v48 continuation · 34.0% → 100.0%
- 9♣ chosen by e4b256-55, e6b512-55, e4b512-55, e6b256-55, e4b256-56, e6b512-56, e4b512-56, e6b256-56, e4b256-57, e6b512-57, e4b512-57, e6b256-57, e4b256-58, e6b512-58, e4b512-58, e6b256-58

### 373 · original · 2♣ → J♣

Hand 2♣ J♣ 3♦ · Trump upcard 5♦ · Bid 2 · Taken 1 · Current trick 5♣ 9♠ 10♣

- plain continuation · 34.2% → 94.5%
- v48 continuation · 33.4% → 92.0%
- 2♣ chosen by e6b256-56, e6b256-57
- J♣ chosen by e4b256-55, e6b512-55, e4b512-55, e6b256-55, e4b256-56, e6b512-56, e4b512-56, e4b256-57, e6b512-57, e4b512-57, e4b256-58, e6b512-58, e4b512-58, e6b256-58

### 82 · original · 2♣ → 8♣

Hand 2♣ 8♣ 10♣ K♠ · Trump upcard 9♣ · Bid 3 · Taken 0 · Current trick 2♦

- plain continuation · 50.4% → 65.8%
- v48 continuation · 54.9% → 66.4%
- 2♣ chosen by e6b512-55, e6b512-56, e6b256-56, e4b256-57, e4b512-57, e6b256-57, e6b512-58, e6b256-58
- 8♣ chosen by e4b256-55, e4b512-55, e6b256-55, e4b256-56, e4b512-56, e6b512-57, e4b256-58, e4b512-58

### 410 · v48 · Q♠ → J♥

Hand J♥ K♥ 4♠ Q♠ · Trump upcard Q♥ · Bid 3 · Taken 0 · Current trick 6♣

- plain continuation · 0.8% → 38.5%
- v48 continuation · 3.7% → 27.7%
- J♥ chosen by e4b256-55, e6b512-55, e6b256-55, e4b256-56, e6b256-56, e6b256-57, e6b256-58
- Q♠ chosen by e4b512-55, e6b512-56, e4b512-56, e4b256-57, e6b512-57, e4b512-57, e4b256-58, e6b512-58, e4b512-58

### 596 · v48 · K♠ → 9♣

Hand 9♣ K♠ · Trump upcard 4♠ · Bid 3 · Taken 2 · Current trick 4♦ 9♥ 10♦

- plain continuation · 33.6% → 95.3%
- v48 continuation · 35.2% → 95.9%
- 9♣ chosen by e4b256-55, e6b512-55, e4b512-55, e6b256-55, e4b256-56, e6b512-56, e4b512-56, e6b256-56, e4b256-57, e6b512-57, e4b512-57, e6b256-57, e4b256-58, e6b512-58, e4b512-58, e6b256-58

### 628 · v48 · 8♥ → K♥

Hand 8♥ 9♥ K♥ K♠ · Trump upcard 4♥ · Bid 3 · Taken 1 · Current trick 3♥ 10♥ J♥

- plain continuation · 19.3% → 71.1%
- v48 continuation · 33.0% → 48.6%
- 8♥ chosen by e4b256-55, e6b512-55, e6b512-56, e6b256-56, e4b256-57, e6b512-57, e4b512-57, e6b256-57, e4b256-58, e6b512-58, e4b512-58, e6b256-58
- 9♥ chosen by e4b512-55, e6b256-55, e4b256-56
- K♥ chosen by e4b512-56

### 1146 · averaged · 10♠ → A♥

Hand A♦ A♥ 10♠ · Trump upcard 10♥ · Bid 2 · Taken 0 · Current trick 5♣

- plain continuation · 34.2% → 71.1%
- v48 continuation · 34.0% → 68.4%
- A♦ chosen by e4b256-55, e6b512-56, e4b512-56, e6b256-57, e4b512-58
- 10♠ chosen by e6b512-55, e4b512-55, e6b256-55, e4b256-56, e6b256-56, e4b256-57, e6b512-57, e4b512-57, e4b256-58, e6b512-58, e6b256-58

### 992 · averaged · K♠ → A♥

Hand A♥ K♠ · Trump upcard K♥ · Bid 3 · Taken 1 · Current trick on lead

- plain continuation · 36.5% → 64.6%
- v48 continuation · 43.9% → 67.4%
- A♥ chosen by e4b256-55, e4b512-56
- K♠ chosen by e6b512-55, e4b512-55, e6b256-55, e4b256-56, e6b512-56, e6b256-56, e4b256-57, e6b512-57, e4b512-57, e6b256-57, e4b256-58, e6b512-58, e4b512-58, e6b256-58
