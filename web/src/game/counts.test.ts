import { expect, it } from "vitest";
import fixtures from "./__fixtures__/counts.json";
import type { RoundState } from "./engine";
import { COUNT_OBS_SIZE, OBS_SIZE, encodeObservation } from "./encoding";

it("matches the Python V3-B suffix, including visible cards from the current trick", () => {
  for (const {state, suffix} of fixtures) {
    const round = {
      ...state,
      trickLeader: state.currentTrick[0]?.[0] ?? state.currentPlayer,
      roundScores: null,
    } as RoundState;
    const obs = encodeObservation(round, state.currentPlayer, true, true);
    expect(obs.length).toBe(COUNT_OBS_SIZE);
    expect(obs.slice(0, OBS_SIZE)).toEqual(encodeObservation(round, state.currentPlayer));
    suffix.forEach((value, i) => expect(obs[OBS_SIZE + i]).toBeCloseTo(value, 5));
  }
});
