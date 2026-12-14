import { expect, it } from "vitest";
import { Suit } from "./cards";
import { encodeObservation, OBS_SIZE, VOID_OBS_SIZE } from "./encoding";
import { dealRound, placeBid, playCard, type RoundState } from "./engine";

it("tracks the same public voids as Python's test_public_history_and_rotation", () => {
  let state: RoundState = {
    ...dealRound(2, 2),
    trumpSuit: Suit.HEARTS,
    trumpCard: 26,
    hands: [[31, 33], [16, 40], [1, 13], [12, 38]],
  };
  const suffix = (seat: number) => {
    const v3 = encodeObservation(state, seat, true);
    expect(v3.length).toBe(VOID_OBS_SIZE);
    expect(v3.slice(0, OBS_SIZE)).toEqual(encodeObservation(state, seat));
    return Array.from(v3.slice(OBS_SIZE));
  };
  for (let i = 0; i < 4; i++) state = placeBid(state, 1);
  expect(suffix(3)).toEqual(Array(12).fill(0));
  // A♣, 7♥, 5♦. Seats 0 and 1 have both shown out of clubs.
  for (const card of [12, 31, 16]) state = playCard(state, card).nextState;
  expect(suffix(2)).toEqual([0,0,0,0, 0,0,1,0, 0,0,1,0]);
  state = playCard(state, 1).nextState;
  expect(suffix(0)).toEqual([0,0,1,0, 0,0,0,0, 0,0,0,0]);
  for (const card of [33, 40]) state = playCard(state, card).nextState;
  expect(suffix(0)).toEqual([1,0,1,0, 0,0,0,0, 0,0,0,0]);
});
