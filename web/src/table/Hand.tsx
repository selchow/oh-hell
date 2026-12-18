import {useRef,useState,type CSSProperties,type PointerEvent} from "react";
import {cardLabel, isRedSuit, rankLabel, suitOf, suitSymbol, SUIT_NAMES} from "@/game/cards";

export function Face({card}:{card:number}) {
  return <span className={isRedSuit(suitOf(card))?"face red":"face"} aria-hidden>
    <span>{rankLabel(card)}</span><span>{suitSymbol(suitOf(card))}︎</span>
  </span>
}

interface Props {
  cards:number[]; legal:number[]; active:boolean;
  suggested?:number|null; selected:number|null; setSelected:(card:number|null)=>void; play:(card:number)=>void;
  setReady:(ready:boolean)=>void
}
type Press = {id:number; start:number; x:number; y:number; step:number; moved:boolean; index:number; pull:number};
const threshold=54;

export function Hand({cards,legal,active,suggested,selected,setSelected,play,setReady}:Props){
  const gesture=useRef<Press|null>(null);
  const [lift,setLift]=useState(0);
  const count=cards.length;
  const tap=(c:number)=>{
    if(!active || !legal.includes(c)) return;
    if(selected===c) play(c);
    else setSelected(c);
  };
  function start(e:PointerEvent<HTMLButtonElement>,index:number){
    if(!active || !e.isPrimary || e.button!==0 || gesture.current) return;
    const el=e.currentTarget;
    const step=count>1 ? (el.parentElement!.children[1] as HTMLElement).offsetLeft -
      (el.parentElement!.children[0] as HTMLElement).offsetLeft : 1000;
    el.setPointerCapture(e.pointerId);
    gesture.current={id:e.pointerId,start:index,index,x:e.clientX,y:e.clientY,step,moved:false,pull:0};
  }
  function move(e:PointerEvent<HTMLButtonElement>){
    const g=gesture.current;
    if(!g || g.id!==e.pointerId) return;
    const dx=e.clientX-g.x, dy=g.y-e.clientY;
    if(!g.moved && Math.hypot(dx,dy)<9) return;
    g.moved=true;
    // Once lifted, lock the card so the natural arc of a thumb can't change it.
    if(g.pull<24){
      g.index=Math.max(0,Math.min(count-1,g.start+Math.round(dx/g.step)));
    }
    const card=cards[g.index];
    const valid=legal.includes(card);
    setSelected(valid ? card : null);
    g.pull=valid ? Math.max(0,dy) : 0;
    // Compress upward travel so the hand never crosses into the turn text.
    setLift(Math.min(1,g.pull/threshold));
    setReady(g.pull>=threshold);
  }
  function finish(e:PointerEvent<HTMLButtonElement>,cancel=false){
    const g=gesture.current;
    if(!g || g.id!==e.pointerId) return;
    if(!cancel) move(e);
    gesture.current=null;
    setReady(false); setLift(0);
    if(cancel || g.y-e.clientY < -38) {setSelected(null); return}
    const c=cards[g.index];
    if(!g.moved) tap(c);
    else if(g.pull>=threshold && legal.includes(c)) play(c);
  }
  return <div className="hand fan" data-size={count}
    style={{'--n':count} as CSSProperties}>
    {cards.map((c,i)=>{
      const t=(i-(count-1)/2)/4.5;
      const picked=selected===c;
      const allowed=active && legal.includes(c);
      return <button key={c} type="button" data-slot={i}
        className={'slot'+(picked?' picked':'')+(suggested===c?' suggested':'')+(active && !allowed?' muted':'')}
        aria-label={rankLabel(c)+' of '+SUIT_NAMES[suitOf(c)]}
        aria-disabled={!allowed} aria-pressed={picked} tabIndex={allowed?0:-1}
        style={{'--i':i,'--tilt':t*10+'deg','--dip':t*t*15+'px','--pull':picked?lift:0} as CSSProperties}
        onPointerDown={e=>start(e,i)} onPointerMove={move} onPointerUp={e=>finish(e)}
        onPointerCancel={e=>finish(e,true)} onLostPointerCapture={e=>finish(e,true)}
        onClick={e=>{if(e.detail===0)tap(c)}} onContextMenu={e=>e.preventDefault()}>
        <span className="paper" title={cardLabel(c)}><Face card={c}/></span>
      </button>
    })}
  </div>
}
