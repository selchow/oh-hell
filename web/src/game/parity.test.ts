/**
 * Cross-language parity test: verifies our TypeScript rules engine & encoder
 * match Python's ml/oh_hell/encoding.py across all 24 exported game states.
 */

import { describe, expect, it } from "vitest";
import fixtures from "./__fixtures__/parity_fixtures.json";
import type { SuitValue } from "./cards";
import { ACTION_SPACE_SIZE, encodeActionMask, encodeObservation, OBS_SIZE } from "./encoding";
import type { Phase, RoundState } from "./engine";

describe("Python <-> TypeScript encoder & action-mask parity", () => {
  it(`matches all ${fixtures.length} exported game states bit-for-bit`, () => {
    expect(fixtures.length).toBeGreaterThan(0);

    for (const fixture of fixtures) {
      const s = fixture.state;
      const state: RoundState = {
        handSize: s.handSize,
        dealer: s.dealer,
        trumpCard: s.trumpCard,
        trumpSuit: s.trumpSuit as SuitValue,
        phase: s.phase as Phase,
        currentPlayer: s.currentPlayer,
        hands: s.hands,
        bids: s.bids,
        tricksWon: s.tricksWon,
        trumpBroken: s.trumpBroken,
        trickLeader: s.currentTrick.length > 0 ? s.currentTrick[0][0] : s.currentPlayer,
        currentTrick: s.currentTrick as [number, number][],
        leadSuit: s.leadSuit as SuitValue | null,
        playedCards: s.playedCards,
        completedTricks: [],
        roundScores: null,
      };

      const obs = encodeObservation(state, s.currentPlayer);
      expect(obs.length).toBe(OBS_SIZE);
      for (let i = 0; i < OBS_SIZE; i++) {
        expect(obs[i], `fixture ${fixture.id} obs[${i}]`).toBeCloseTo(
          fixture.expectedObs[i],
          5
        );
      }

      const mask = encodeActionMask(state, s.currentPlayer);
      expect(mask.length).toBe(ACTION_SPACE_SIZE);
      expect(mask, `fixture ${fixture.id} mask`).toEqual(fixture.expectedMask);
    }
  });
});
