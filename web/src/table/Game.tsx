import {useEffect,useRef,useState} from "react";
import {totalsFor,type Match,type Score} from "./match";
import {Menu, History, ChartNoAxesColumn, X, ChevronRight, ArrowUp, Home} from "lucide-react";
import {Button} from "@/components/ui/button";
import {loadOhHellModel,predictForState,type BotPrediction} from "@/ai/onnxBot";
import {cardLabel,suitOf,SUIT_NAMES} from "@/game/cards";
import {dealRound,getLegalCards,getLegalBids,placeBid,playCard,type RoundState,type CompletedTrick} from "@/game/engine";
import {names,ordered,winner,fallback} from "./table";
import {Face,Hand} from "./Hand";
import {Rat} from "./Rat";
import "./style.css";

type Sheet='Table settings'|'Scores'|'Last trick'|'Coach';

const model="/models/oh_hell_v3a_20m.onnx";

const seats=['south','west','north','east'];
const label=(seat:number)=>seat===0?'You':names[seat];

export function Game({initial,save,home,newGame}:{
  initial: Match; save:(match:Match)=>void; home:()=>void; newGame:()=>void;
}){
  const auto=initial.auto;
  const [r,setRound]=useState(initial.round);
  const [history,setHistory]=useState<Score[]>(initial.history);
  const [finished,setFinished]=useState<CompletedTrick|null>(null);
  const [selected,select]=useState<number|null>(null);
  const [ready,setReady]=useState(false);
  const [hintOverride,setHint]=useState<boolean|null>(null);
  const [collecting,setCollecting]=useState(false);
  const [sheet,setSheet]=useState<Sheet|null>(null);
  const [offline,setOffline]=useState(false);
  const [prediction,setPrediction]=useState<BotPrediction|null>(null);

  const dialog=useRef<HTMLDialogElement>(null);
  const paused=!!sheet;
  const mine=!finished && r.currentPlayer===0;
  const hint=mine && (hintOverride??auto);
  const bidding=r.phase==='bidding';
  const over=!finished && r.phase==='round_over';
  const active=mine && !bidding;
  const cards=ordered(r.hands[0]);
  const legal=getLegalCards(r,0);
  const plays=finished?.plays??r.currentTrick;
  const winning=winner(plays,r.trumpSuit);
  const bid=r.bids[0];
  const left=(bid??0)-r.tricksWon[0];
  const totalBids=r.bids.reduce<number>((a,b)=>a+(b??0),0);
  const last=r.completedTricks.at(-1);
  const scores=over?[...history,{size:r.handSize,points:r.roundScores!}]:history;
  const totals=totalsFor(scores);
  const advice=bidding?prediction?.bestBid:prediction?.bestCard;

  useEffect(()=>{
    save({round:r,history,auto});
  },[r,history,auto,save]);

  function reset(round:RoundState,past:Score[]=[]){
    setHistory(past); setRound(round); setFinished(null); setSheet(null);
    setPrediction(null); select(null); setReady(false); setHint(null); setCollecting(false);
  }
  function act(action:number){
    setPrediction(null); select(null); setReady(false); setHint(null); setCollecting(false);
    if(bidding) setRound(placeBid(r,action));
    else {
      const {nextState,completedTrick}=playCard(r,action);
      setRound(nextState); setFinished(completedTrick);
    }
  }
  useEffect(()=>{
    if(sheet) dialog.current?.showModal();
    else dialog.current?.close();
  },[sheet]);
  useEffect(()=>{
    if(paused || !finished) return;
    // Let the winning play land, hold the result, then sweep the trick away.
    const id=setTimeout(()=>{
      if(!collecting) setCollecting(true);
      else { setCollecting(false); setFinished(null) }
    },collecting?340:1680);
    return ()=>clearTimeout(id);
  },[paused,finished,collecting]);
  useEffect(()=>{
    if(finished || r.currentPlayer===null) return;
    let ignore=false;
    if(!offline) loadOhHellModel(model).then(()=>predictForState(r,r.currentPlayer!))
      .then(p=>{if(!ignore)setPrediction(p)})
      .catch(()=>{if(!ignore)setOffline(true)});
    return ()=>{ignore=true};
  },[r,finished,offline]);
  useEffect(()=>{
    if(paused || finished || mine || over || (!prediction&&!offline)) return;
    const delay=bidding ? 850 : plays.length===0 ? 780 : getLegalCards(r).length===1 ? 480 : 680;
    const id=setTimeout(()=>act(advice??fallback(r)),delay);
    return ()=>clearTimeout(id);
  },[r,paused,finished,mine,over,prediction,offline,advice]);
  useEffect(()=>{
    function escape(e:KeyboardEvent){if(e.key==='Escape'&&!paused) select(null)}
    window.addEventListener('keydown',escape);
    return ()=>window.removeEventListener('keydown',escape);
  },[paused]);

  function seatName(i:number){
    return <span className="name">{label(i)}{r.dealer===i&&<span className="dealer" aria-label="Dealer">D</span>}</span>
  }
  const status=finished?(finished.winner===0?'You won the trick':names[finished.winner]+' won'):
    over?'Results':!mine?names[r.currentPlayer!] + (bidding?' is bidding':' to play'):
    bidding?'Your bid':
    plays.length?'Your turn':'Your lead';
  const suggestion=offline?'Coach unavailable':advice==null?'Thinking…':
    bidding?'I’d bid '+advice:(plays.length?'I’d play ':'I’d lead ')+cardLabel(advice);
  const instruction=r.leadSuit!==null && legal.some(c=>suitOf(c)===r.leadSuit)
    ?'Follow '+SUIT_NAMES[r.leadSuit].toLowerCase():!plays.length&&!r.trumpBroken&&legal.length<cards.length?'Trump unbroken':'Any card';
  const title=over?(r.handSize===1?'Match results':'Round complete'):sheet;

  return <main className={'game'+(bidding?' bidding':'')}>
    <header>
      <button aria-label="Table settings" onClick={()=>{setSheet('Table settings')}}><Menu/></button>
      <h1>Oh Hell</h1>
    </header>
    <div className="info"><span>Round {history.length+1} <em>of {history.length+r.handSize}</em></span>
      <span>{bidding?'Bidding':over?'Results':'Trick '+(r.completedTricks.length+(finished?0:1))}</span>
      <span>Trump <b className={r.trumpSuit===1||r.trumpSuit===2?'trump red':'trump'}>{cardLabel(r.trumpCard)}︎</b></span>
    </div>
    {!over&&<>
      <section className={'table'+(collecting?' collecting to-'+seats[finished!.winner]:'')} onClick={()=>select(null)} aria-label="Table">
        {[1,2,3,0].map(i=>{
          const card=plays.find(([s])=>s===i)?.[1];
          return <div key={i} className={'seat '+seats[i]}>
            {i!==0&&<div className={'player'+(!finished&&r.currentPlayer===i?' thinking':'')}>
              {seatName(i)}<span>{bidding?r.bids[i]===null?'—':'Bid '+r.bids[i]:r.tricksWon[i]+'/'+r.bids[i]}</span>
            </div>}
            {card!==undefined?<div className={'played'+(winning===i?' winning':'')} key={card}>
              <span className="paper" aria-label={cardLabel(card)}><Face card={card}/></span>
              <small>{winning===i?(finished?'Won':'Winning'):plays[0][0]===i?'Led':''}</small>
            </div>:i!==0&&<div className="backs" aria-hidden><i/><i/><i/></div>}
          </div>
        })}
      </section>
      <section className={hint?"turn coaching":"turn"} aria-live="polite" onClick={()=>select(null)}>
        {mine && hint ? <button className="tip" aria-haspopup="dialog" aria-label={suggestion+' · Coach analysis'}
          onClick={e=>{e.stopPropagation();setSheet('Coach')}}>
          {suggestion}<ChevronRight aria-hidden size={17} strokeWidth={2.4}/>
        </button> : <h2>{status}</h2>}
        <div>{bidding?<span>{totalBids} of {r.handSize} tricks bid</span>:<>
          {seatName(0)} <span>{r.tricksWon[0]}/{bid}</span>
          <strong>{active?instruction:left===0?'Bid met':left<0?'Over bid':'Need '+left+' more'}</strong>
        </>}</div>
      </section>
      <Hand cards={cards} legal={legal} active={active&&!paused}
       suggested={hint && active ? advice : null} selected={selected} setSelected={select} play={act} setReady={setReady}/>
      {bidding?<div className="bids">{mine?getLegalBids(r).map(b=>
        <button key={b} className={hint&&advice===b?"suggested":""} onClick={()=>act(b)} aria-label={'Bid '+b}>{b}</button>):<span>Waiting for bids…</span>}</div>:
        <div className="hint" aria-live="polite">{active&&(ready?<strong>Release to play {selected!==null&&cardLabel(selected)}</strong>:selected!==null?<button onClick={()=>act(selected)}><ArrowUp size={15}/>Play {cardLabel(selected)}</button>:
          'Tap to select · Slide up to play')}</div>}
    </>}
    <nav>
      <button onClick={()=>setSheet('Last trick')}><History/> Last trick</button>
      <button onClick={()=>setHint(!hint)} disabled={!mine} aria-pressed={hint} className="coach"><Rat/>Coach</button>
      <button onClick={()=>setSheet('Scores')}><ChartNoAxesColumn/> Scores</button>
    </nav>
    <dialog ref={dialog} aria-label={sheet??'Options'} onCancel={()=>setSheet(null)}
      onClick={e=>{if(e.target===dialog.current)setSheet(null)}}>
      <div className="inside">
        <div className="sheetTitle">{sheet==='Coach'&&<Rat/>}<h3>{sheet}</h3><button aria-label="Close" onClick={()=>setSheet(null)}><X/></button></div>
        {sheet==='Table settings'&&<>
          <p>Tap a card to raise it. Tap it again or slide up to play. Slide across the fan to change cards. Tap the table to cancel. Tap Coach on your turn for a hint, then tap the suggestion to compare moves.</p>
          <button className="row" onClick={home}>Back to home <Home size={19}/></button>
          <small>{offline?'Simple bots · Model unavailable':'V3-A 20M · On-device play'}</small>
        </>}
        {sheet==='Last trick'&&(last?<><p>{names[last.winner]} won trick {r.completedTricks.length}.</p>
          <div className="previous">{last.plays.map(([i,c])=><div key={i}><span className="paper"><Face card={c}/></span>{label(i)}</div>)}</div></>:
          <p>No tricks completed yet. The last four plays will appear here in order.</p>)}
        {sheet==='Coach'&&(!mine?<p>Ask me when it’s your turn to bid or play.</p>:offline?<p>The model couldn’t load. You can keep playing with simple bots.</p>:
          advice==null?<p>Considering your options…</p>:<>
          <h2>I’d {bidding?'bid '+advice:(plays.length?'play ':'lead ')+cardLabel(advice)}.</h2>
          <p>{bidding?totalBids+' tricks have been bid so far.':legal.length===1?'There’s only one legal move.':left===0?'You’ve met your bid. Try to avoid taking another trick.':left<0?'You’ve already taken more tricks than you bid.':'You need '+left+' more '+(left===1?'trick':'tricks')+' to make your bid.'}</p>
          <h4>Model preference</h4>
          {(bidding?prediction!.bidProbs.map(a=>({text:'Bid '+a.bid,p:a.prob})):prediction!.cardProbs.map(a=>({text:cardLabel(a.card),p:a.prob})))
            .sort((a,b)=>b.p-a.p).slice(0,4).map(({text,p})=><div className="bar" key={text}><b>{text}</b><progress max={1} value={p}/>{p<.005?'<1':Math.round(p*100)}%</div>)}
          <p className="note">V3-A’s top choices. These weights show how strongly the model favors each move, not your odds of making the bid.</p>
          <Button className="primary" onClick={()=>{if(active)select(advice);setSheet(null)}}>{active?'Select '+cardLabel(advice):'Back to my hand'}</Button>
        </>)}
        {sheet==='Scores'&&<Scores scores={scores} totals={totals}/>}
      </div>
    </dialog>
    {over&&<section className="results"><Rat/><h2>{title}</h2>
      <p>{r.handSize===1?(totals[0]===Math.max(...totals)?'Top of the table!':names[totals.indexOf(Math.max(...totals))]+' finished first.'):
         r.roundScores![0]?'Bid met! +'+r.roundScores![0]+' points.':'You took '+r.tricksWon[0]+' and bid '+bid+'.'}</p>
      <Scores scores={scores} totals={totals}/>
      <Button className="primary" onClick={()=>r.handSize===1?newGame():reset(dealRound(r.handSize-1,(r.dealer+1)%4),scores)}>
        {r.handSize===1?'Play again':'Deal next round'}</Button>
      <button className="leave" onClick={home}>Back to home</button>
    </section>}
  </main>
}

export function Scores({scores,totals}:{scores:Score[];totals:number[]}){
  return <table><thead><tr><th>Cards</th>{names.map(n=><th key={n}>{n}</th>)}</tr></thead>
    <tbody>{scores.map(s=><tr key={s.size}><th>{s.size}</th>{s.points.map((p,i)=><td key={i}>{p}</td>)}</tr>)}</tbody>
    <tfoot><tr><th>Total</th>{totals.map((p,i)=><td key={i}>{p}</td>)}</tr></tfoot></table>
}
