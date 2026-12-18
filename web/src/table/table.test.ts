import { saveMatch, start, totalsFor } from "./match";
import { expect, test } from "vitest";
import { dealRound, getLegalCards, placeBid, playCard } from "@/game/engine";
import { fallback, opening, winner } from "./table";

test("the preview starts on a legal choice among three adjacent clubs", () => {
  const r=opening();
  const deck=[r.trumpCard,...r.hands.flat(),...r.currentTrick.map(([,c])=>c)];
  expect(new Set(deck).size).toBe(41);
  expect(r.currentPlayer).toBe(0);
  expect(getLegalCards(r)).toEqual([12,6,0]);
  expect(winner(r.currentTrick,r.trumpSuit)).toBe(3);
});

test("trick display and fallback moves agree with the engine throughout a match", () => {
  for(let size=10;size>=1;size--){
    let r=dealRound(size,size%4);
    while(r.phase==="bidding") r=placeBid(r,fallback(r));
    while(r.phase==="playing"){
      const result=playCard(r,fallback(r));
      const t=result.completedTrick;
      if(t) expect(winner(t.plays,r.trumpSuit)).toEqual(t.winner);
      r=result.nextState;
    }
    expect(r.completedTricks).toHaveLength(size);
  }
});


test("resuming keeps earlier scores and completing the final round archives once", () => {
  const match = start(1, true);
  const history = [{size: 2, points: [11, 10, 0, 0]}];
  const library = saveMatch({active: null, recent: []}, {...match, history});
  expect(library.active?.auto).toBe(true);
  expect(library.recent).toHaveLength(0);
  let round = library.active!.round;
  while (round.phase === "bidding") round = placeBid(round, fallback(round));
  while (round.phase === "playing") round = playCard(round, fallback(round)).nextState;
  const saved = saveMatch(library, {...match, round, history});
  expect(saved.active).toBeNull();
  expect(saved.recent).toHaveLength(1);
  expect(totalsFor(saved.recent[0].scores)).toEqual(
    history[0].points.map((points, i) => points + round.roundScores![i])
  );
});
