import { rankOf, suitOf } from "@/game/cards";
import { dealRound, getLegalCards, placeBid, playCard, type RoundState } from "@/game/engine";

export const names = ["You", "Sam", "June", "Milo"];
export const suits = [3, 2, 0, 1];
export function ordered(hand: readonly number[]) {
  return [...hand].sort((a,b) => suits.indexOf(suitOf(a)) - suits.indexOf(suitOf(b)) || b-a);
}

// A reproducible first trick. All four hands, flip and opening plays are disjoint.
export function opening() {
  const hand = [51,46,41,37,31,27,12,6,0,22];
  const leads = [4,7,10];
  const trumpCard = 32;
  const rest = Array.from({length:52},(_,i)=>(17*i+3)%52)
    .filter(c=>![...hand,...leads,trumpCard].includes(c));
  let r: RoundState = {...dealRound(10,0), trumpCard, trumpSuit:suitOf(trumpCard),
    hands:[hand,...leads.map((c,i)=>[c,...rest.slice(i*9,i*9+9)])]};
  for (const b of [2,3,1,3]) r=placeBid(r,b);
  for (const c of leads) r=playCard(r,c).nextState;
  return r;
}

export function winner(plays: RoundState["currentTrick"], trump: number) {
  if (!plays.length) return null;
  const lead=suitOf(plays[0][1]);
  const strength=(c:number)=>(suitOf(c)===trump ? 26 : suitOf(c)===lead ? 13 : 0)+rankOf(c);
  return plays.reduce((a,b)=>strength(a[1])>strength(b[1])?a:b)[0];
}

export function fallback(r:RoundState) {
  if(r.phase==="bidding") return r.hands[r.currentPlayer!].filter(c =>
    rankOf(c)===12 || (suitOf(c)===r.trumpSuit && rankOf(c)>=7)).length;
  const seat=r.currentPlayer!;
  const need=r.tricksWon[seat]<r.bids[seat]!;
  const cards=getLegalCards(r).sort((a,b)=>rankOf(a)-rankOf(b));
  return cards.find(c=>(winner([...r.currentTrick,[seat,c]],r.trumpSuit)===seat)===need) ?? cards[0];
}
