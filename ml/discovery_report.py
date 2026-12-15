"""Build an offline decision browser from confirmed rollout files."""
import argparse
import html
import json
from pathlib import Path

from oh_hell import card_to_str, suit_of
from oh_hell.encoding import opponent_voids
from oh_hell.scenarios import replay


def describe(case, result, check):
    rnd = replay(case)
    seat = rnd.current_player
    old, new = result["preferred"], result["challenger"]
    hand = rnd.hands[seat]
    def trick(plays):
        return [[p, card_to_str(c)] for p,c in plays]
    tags = ["Lead" if not rnd.current_trick else "Respond",
            "Bid met" if rnd.bids[seat] == rnd.tricks_won[seat] else "Needs tricks"]
    if opponent_voids(rnd, seat).any():
        tags.append("Known void")
    if suit_of(new) == rnd.trump_suit:
        tags.append("Alternative trump")
    if result["weights"][str(old)] >= .95:
        tags.append("≥95% preference")
    if check:
        tags.append("Both policies" if check["adjusted_p"] <= .05 else "Policy sensitive")
    return dict(id=case["id"], game=case["game"], seat=seat, dealer=rnd.dealer, count=rnd.hand_size,
                hand=[card_to_str(c) for c in hand], flip=card_to_str(rnd.trump_card),
                broken=rnd.trump_broken, bids=rnd.bids, won=rnd.tricks_won, tags=tags,
                history=[[trick(t.plays),t.winner] for t in rnd.completed_tricks],
                current=trick(rnd.current_trick), old=card_to_str(old), new=card_to_str(new),
                moves=[dict(card=card_to_str(c), weight=result["weights"][str(c)],
                            exact=result["exact"][str(c)], other=check["exact"][str(c)] if check else None)
                       for c in dict.fromkeys([old,new,*rnd.legal_cards()])],
                gain=result["gain"], wins=result["wins"], losses=result["losses"],
                confirmed=result["confirmed"], other=check["gain"] if check else None)


def render(folder):
    def read(name):
        return json.loads((folder / (name + ".json")).read_text())
    protocol = read("protocol")
    cases = read("bank")["cases"]
    checks = read("recheck") if (folder/"recheck.json").exists() else {}
    extra = {r["id"]:r for r in checks.get("rows", [])}
    rows = [describe(cases[r["id"]], r, extra.get(r["id"])) for r in read("confirm")]
    data = dict(rows=rows, positions=len(cases), samples=protocol["samples"],
                shortlist=min(len(cases),protocol["shortlist"]), check=checks.get("continuation"),
                checkSamples=checks.get("samples"))
    template = Path(__file__).with_name("discovery.html").read_text()
    title = html.escape(Path(protocol["model"]).stem)
    page = template.replace("MODEL_NAME", title).replace("FOLLOW_NAME",html.escape(Path(protocol["continuation"]).stem))
    (folder / "index.html").write_text(page.replace("/*DATA*/", json.dumps(data).replace("<",r"\u003c")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    render(parser.parse_args().folder)
