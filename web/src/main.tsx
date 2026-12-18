import { useCallback, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { BookOpen, ChevronLeft, ChevronRight, History, Layers } from "lucide-react";
import { Game, Scores } from "./table/Game";
import { Rat } from "./table/Rat";
import { loadLibrary, saveMatch, start, storageKey, totalsFor, type Match } from "./table/match";

type Page = "Home" | "New game" | "Game history" | "How to play" | Match;

function Logo() {
  return <div className="brand">
    <h1>Oh Hell</h1>
    <div className="mascot" aria-hidden="true">
      <Rat/>
      <svg viewBox="0 0 300 185" fill="var(--blue)" stroke="white" strokeWidth="2">
        {[-20,20,0].map(angle =>
          <g key={angle} transform={`rotate(${angle} 150 125) translate(${angle*2.9} 0)`}>
            <rect x="101" y="7" width="98" height="137" rx="9"/>
            <rect x="108" y="14" width="84" height="123" rx="5" strokeWidth="1.5"/>
            <circle cx="150" cy="75" r="10"/>
          </g>
        )}
        {[121,179].map(x =>
          <path key={x} transform={`translate(${x} 8)`} fill="white" stroke="var(--blue)"
            strokeLinecap="round" d="M-11 0C-11-15 11-15 11 0Q11 9 5 6Q0 11-5 6Q-11 9-11 0M-5 6V2M5 6V2"/>
        )}
      </svg>
    </div>
  </div>
}

function App() {
  const [library, setLibrary] = useState(loadLibrary);
  const [page, setPage] = useState<Page>("Home");
  const [size, setSize] = useState(library.active?.history[0]?.size ?? library.active?.round.handSize ?? 10);
  const [auto, setAuto] = useState(library.active?.auto ?? false);
  const [temporary, setTemporary] = useState(false);
  const save = useCallback((match: Match) => setLibrary(old => saveMatch(old, match)), []);
  const home = () => setPage("Home");
  const setup = () => setPage("New game");
  const { active, recent } = library;

  useEffect(() => {
    try {
      localStorage.setItem(storageKey, JSON.stringify(library));
    } catch {
      setTemporary(true);
    }
  }, [library]);

  if (typeof page === "object")
    return <Game initial={page} save={save} home={home} newGame={setup}/>;

  return <main className="lobby" key={page}>
    {temporary && <small role="status">Storage unavailable. Games last until you close or refresh this page.</small>}
    {page === "Home" ? <>
      <Logo/>
      <button className="primary" onClick={() => active ? setPage(active) : setup()}>
        {active ? "Resume game" : "New game"}
      </button>
      <p className="caption">{active
        ? `Round ${active.history.length+1} of ${active.history.length+active.round.handSize} · 4 players`
        : "4 players · Play against the AI"}</p>
      {active && <button className="item" onClick={setup}><Layers/>New game<ChevronRight/></button>}
      <button className="item" onClick={() => setPage("Game history")}><History/>Game history<ChevronRight/></button>
      <button className="item" onClick={() => setPage("How to play")}><BookOpen/>How to play<ChevronRight/></button>
    </> : <header><button aria-label="Home" onClick={home}><ChevronLeft/></button>{page}</header>}
    {page === "New game" && <>
      <h2>Table</h2>
      <div className="item">Players<span>You + 3 bots</span></div>
      <label className="item">Starting hand
        <select value={size} onChange={e => setSize(Number(e.target.value))}>
          {Array.from({length:10}, (_, i) => <option key={i} value={10-i}>{10-i} {i===9?"card":"cards"}</option>)}
        </select>
      </label>
      <div className="item">Opponents<span>V3-A · 20M</span></div>
      <h2>House rules</h2>
      <div className="item">Screw the dealer<span>Off</span></div>
      <div className="item">Break trump first<span>On</span></div>
      <h2><Rat/> Coach</h2>
      <label className="item">Hints
        <select value={auto?"auto":"manual"} onChange={e => setAuto(e.target.value==="auto")}>
          <option value="manual">On request</option><option value="auto">Every turn</option>
        </select>
      </label>
      <div className="deal">
        {active && <p className="caption">Dealing replaces your unfinished game.</p>}
        <button className="primary" onClick={() => {
          if (!active || window.confirm("Replace your unfinished game?")) setPage(start(size,auto));
        }}>Deal cards</button>
      </div>
    </>}
    {page === "Game history" && <>
      <h2>Recent games</h2>
      <p>Your last 20 completed games are saved on this device.</p>
      {!recent.length && <p>Finish a game to see your scores here.</p>}
      {recent.map(({date,scores}) =>
        <details key={date}>
          <summary>{new Date(date).toLocaleString()} · You scored {totalsFor(scores)[0]}</summary>
          <Scores scores={scores} totals={totalsFor(scores)}/>
        </details>)}
    </>}
    {page === "How to play" && <>
      <h2>Make your bid</h2>
      <p>Predict exactly how many tricks you’ll win, even if it’s zero. The player to the dealer’s left bids first and leads the first trick. The dealer bids last and can choose any legal number.</p>
      <h2>Play a trick</h2>
      <p>Follow the first card’s suit if you can. Otherwise play any card. The highest trump wins, or the highest card of the led suit if nobody plays trump. The winner leads next.</p>
      <p>The face-up card sets trump. You can’t lead trump until someone plays it, unless you only have trump left.</p>
      <h2>Keep score</h2>
      <p>Make your bid exactly to score 10 plus your bid. Miss it and score zero. Each round deals one fewer card down to one. Highest total wins.</p>
      <h2><Rat/> At the table</h2>
      <p>Tap twice or slide up to play. Tap the table to cancel. Tap Coach for a hint, then the suggestion to compare moves.</p>
      <button className="primary" onClick={home}>Back to home</button>
    </>}
  </main>
}

createRoot(document.getElementById("root")!).render(<App/>);
