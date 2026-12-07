# Oh Hell — Official v1 Ruleset

This document is the single source of truth for the **Oh Hell RL** game engine, reinforcement learning environment, and browser web app. All v1 components must strictly follow these rules.

---

## 1. Overview & Setup
* **Players:** 4 players seated clockwise (`0 → 1 → 2 → 3`).
* **Deck:** Standard 52-card deck.
  * **Suits:** Clubs (`♣`), Diamonds (`♦`), Hearts (`♥`), Spades (`♠`).
  * **Ranks (low to high):** `2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A` (Ace is high).
* **Ladder (Rounds):** 10 rounds descending from **10 cards down to 1 card** (`10 → 9 → 8 → 7 → 6 → 5 → 4 → 3 → 2 → 1`).
* **Dealer Rotation:** The starting dealer for Round 1 is chosen at random. After each round, the dealer role passes one seat clockwise (to the dealer's left).

---

## 2. Dealing & Trump Selection
1. Shuffle a fresh 52-card deck at the start of every round.
2. Deal `hand_size` cards to each of the 4 players (`hand_size` ranges from `10` down to `1`).
3. Flip the **next card from the top of the remaining deck** face-up on the table:
   * Its suit is the **trump suit** for the round.
   * All players can see the exact card (which means every player knows that specific card is out of play for the round).
   * Because the maximum hand size is 10 (`4 × 10 = 40` cards dealt), there is always a card available to flip for trump (no "No Trump" rounds in v1).

---

## 3. Bidding Phase
1. Starting with the player **to the left of the dealer** and proceeding clockwise, each player announces a bid equal to the exact number of tricks they expect to win in the round.
2. **Valid Bids:** Any integer from `0` to `hand_size` (inclusive).
3. **No Hook in v1:** The dealer (who bids last) has **no restriction** — they may bid any valid number from `0` to `hand_size`, even if the total of all four bids equals `hand_size`.
4. All bids are public and remain visible for the entire round.

---

## 4. Trick-Taking Phase
A round consists of `hand_size` tricks.

1. **Leading:**
   * The player **to the left of the dealer** leads Trick 1.
   * The winner of each trick leads the next trick.
2. **Following Suit:**
   * Play proceeds clockwise from the leader until all 4 players have played one card.
   * Players **must follow the led suit** if they hold at least one card of that suit.
   * If a player has no cards of the led suit, they may play any card in their hand (including a trump card).
3. **Breaking Trump (Required in v1):**
   * At the start of each round, trump is **unbroken**.
   * A player **cannot lead a trump card** while trump is unbroken, **unless** their entire remaining hand consists solely of trump cards (which also naturally covers a 1-card round where the leader's single card is trump).
   * Trump becomes **broken** for the rest of the round as soon as any player plays a trump card (either by trumping in when void in the led suit, or by leading trump when holding only trump cards).
   * Once trump is broken, any player may freely lead trump on subsequent tricks.
4. **Winning a Trick:**
   * If one or more trump cards were played in the trick, the **highest-ranked trump card** wins.
   * Otherwise, the **highest-ranked card of the led suit** wins.

---

## 5. Scoring & Winning the Match
Scoring happens at the end of each round:
* **Exact Bid Made** (`tricks_won == bid`): **`10 + bid`** points.
  * Example: Bid `0`, win `0` → `10` points.
  * Example: Bid `3`, win `3` → `13` points.
* **Missed Bid** (`tricks_won != bid`): **`0`** points (no negative penalty and no points per trick taken).

After the final (1-card) round, the player with the highest cumulative score wins the match. Ties are shared.

---

## 6. Planned Follow-Ups (Out of Scope for v1)
To keep the v1 engine and RL training loop clean, the following ideas are intentionally deferred to future iterations:
* **Configurable "Screw the Dealer" (Hook) Rule:** Optional toggle restricting the dealer from making total bids equal `hand_size` (with an input flag in the model's state vector so a single model can adapt to both modes).
* **Configurable "Break Trump" Rule:** Optional toggle allowing trump to be led at any time.
* **Bot Personalities:** Training distinct playstyles (e.g., aggressive high-bidder vs. cautious point-protector) via reward shaping.
* **Ladder Variants:** Support for `10 → 1 → 10` or custom round sequences.
* **Variable Player Counts:** Expanding beyond 4 players (3–8 players).
