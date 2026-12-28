# Tactical review

## Legacy examples

Counts on the 24 selected older mistakes. Other choices have no verdict here.

| Model | Old choice | Tested alternative | Other |
|---|---:|---:|---:|
| card128-55 | 14 | 9 | 1 |
| card128-56 | 8 | 14 | 2 |
| card384-55 | 13 | 8 | 3 |
| card384-56 | 11 | 11 | 2 |
| card512-55 | 5 | 15 | 4 |
| card512-56 | 9 | 13 | 2 |
| card256-55 | 8 | 14 | 2 |
| card256-56 | 8 | 14 | 2 |

## New examples

Each line shows a source choice and a tested improvement. Percentages estimate making the bid under two continuation policies. Other cards may also work. Cases were selected for large gaps and cannot measure population error rates.

### 17 · original · A♣ → 9♣

Hand 9♣ A♣ · Trump upcard 8♣ · Bid 3 · Taken 2 · Current trick 4♠ 7♥ K♣

- plain continuation · 34.4% → 100.0%
- v48 continuation · 34.0% → 100.0%
- 9♣ chosen by card128-55, card128-56, card384-55, card384-56, card512-55, card512-56, card256-55, card256-56

### 373 · original · 2♣ → J♣

Hand 2♣ J♣ 3♦ · Trump upcard 5♦ · Bid 2 · Taken 1 · Current trick 5♣ 9♠ 10♣

- plain continuation · 34.2% → 94.5%
- v48 continuation · 33.4% → 92.0%
- J♣ chosen by card128-55, card128-56, card384-55, card384-56, card512-55, card512-56, card256-55, card256-56

### 82 · original · 2♣ → 8♣

Hand 2♣ 8♣ 10♣ K♠ · Trump upcard 9♣ · Bid 3 · Taken 0 · Current trick 2♦

- plain continuation · 50.4% → 65.8%
- v48 continuation · 54.9% → 66.4%
- 2♣ chosen by card256-55
- 8♣ chosen by card128-56, card384-55, card384-56, card512-55, card512-56, card256-56
- K♠ chosen by card128-55

### 410 · v48 · Q♠ → J♥

Hand J♥ K♥ 4♠ Q♠ · Trump upcard Q♥ · Bid 3 · Taken 0 · Current trick 6♣

- plain continuation · 0.8% → 38.5%
- v48 continuation · 3.7% → 27.7%
- J♥ chosen by card128-56
- 4♠ chosen by card128-55
- Q♠ chosen by card384-55, card384-56, card512-55, card512-56, card256-55, card256-56

### 596 · v48 · K♠ → 9♣

Hand 9♣ K♠ · Trump upcard 4♠ · Bid 3 · Taken 2 · Current trick 4♦ 9♥ 10♦

- plain continuation · 33.6% → 95.3%
- v48 continuation · 35.2% → 95.9%
- 9♣ chosen by card128-55, card128-56, card384-55, card384-56, card512-56, card256-56
- K♠ chosen by card512-55, card256-55

### 628 · v48 · 8♥ → K♥

Hand 8♥ 9♥ K♥ K♠ · Trump upcard 4♥ · Bid 3 · Taken 1 · Current trick 3♥ 10♥ J♥

- plain continuation · 19.3% → 71.1%
- v48 continuation · 33.0% → 48.6%
- 8♥ chosen by card128-56, card512-55, card256-55, card256-56
- 9♥ chosen by card384-56, card512-56
- K♥ chosen by card128-55, card384-55

### 1146 · averaged · 10♠ → A♥

Hand A♦ A♥ 10♠ · Trump upcard 10♥ · Bid 2 · Taken 0 · Current trick 5♣

- plain continuation · 34.2% → 71.1%
- v48 continuation · 34.0% → 68.4%
- A♦ chosen by card128-56, card512-55
- 10♠ chosen by card128-55, card384-55, card384-56, card512-56, card256-55, card256-56

### 992 · averaged · K♠ → A♥

Hand A♥ K♠ · Trump upcard K♥ · Bid 3 · Taken 1 · Current trick on lead

- plain continuation · 36.5% → 64.6%
- v48 continuation · 43.9% → 67.4%
- A♥ chosen by card128-55, card128-56, card384-55, card384-56, card512-55, card256-55, card256-56
- K♠ chosen by card512-56
