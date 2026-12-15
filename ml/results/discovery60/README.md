# Endgame decision review · 60M entropy model

[Browse the 24 finalists](index.html) · [Method](../../EVALUATION.md#finding-costly-card-choices) · [Settings and model hash](protocol.json)

10,000 non-forced decisions from 138 complete self-play matches and part of
a 139th. The [recorded deals](bank.json) support replay. The browser shows
only cards known to the actor. We [screened all moves](screen.json),
[refined 200 cases](refine.json) and [confirmed 24 nominated moves](confirm.json).
All 24 passed with the 60M continuation. With [V3-A continuing](recheck.json),
23 passed. These are selected examples, not population frequencies.

- **#4331**. Two-card opening, bid two, A♥ up. K♥ draws one heart from
  every holder, so the 2♥ then wins unless a seat held two hearts.
  Leading 2♥ wins both only if no one holds hearts. Among 49 unknown
  cards, 10 hearts can occupy six opponent slots or 43 stock slots.
  Ignoring bid likelihood, low-first success is C(39,6)/C(49,6) = 23.33%.
  High-first success is the sum over k = 0…3 of C(3,k) × 2^k ×
  C(43,10−k) / C(49,10) = 88.82%. Drawing the highest trump first
  weakly dominates here even if bids change the inferred probabilities.
- **#72, #1311, #4616**. In each, second to play with two cards left,
  void in the led suit and needing one trick, the model discarded a low
  side card. Trumping now increased the make rate by roughly 49–55
  percentage points. Test how this changes with seat order and trump rank.
- **#5928**. The largest gain, 7♥ over 4♥, flipped from +9.75 to −1.11
  points with a different continuation. Changing all four policies cannot
  identify which seat drove the reversal.

[V3-A comparison](v3a-20m.json). The two policies disagreed 3,343 times.
V3-A lost an estimated 0.137 points per decision on average, approximate
95% interval 0.118–0.157 lost, with 60M continuing. For a targeted
[legacy check](legacy-trump.json), filter disagreements to leads at bid
where 60M led a 5–9 trump and V3-A led a non-trump. Of 190 cases, take
the ten largest screening gains and retest each on 2,000 fresh samples
(seed string 970000/legacy/ID), with 60M continuing. All ten favored
the trump. This is a targeted follow-up, not an independent discovery
of the middling-trump hypothesis.
