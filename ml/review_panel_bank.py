"""Replay both selected tactical sets on frozen policies without exposing hidden hands."""
import argparse
import json
from pathlib import Path

from evaluate import load
from evaluate_panel import frozen, original, v48, opponents
from evaluate_panel_bank import classify
from oh_hell import card_to_str
from oh_hell.evaluation import perspective
from oh_hell.scenarios import replay


def review(root, agents, hashes, out):
    legacy = json.loads((root/"legacy.json").read_text())
    old = json.loads(Path("results/discovery60/bank.json").read_text())["cases"]
    fresh = json.loads((root/"cases.json").read_text())
    findings = json.loads((root/"confirmed.json").read_text())
    lines = ["# Tactical review", "", "## Legacy examples", "",
             "Counts on the 24 selected older mistakes. Other choices have no verdict here.", "",
             "| Model | Old choice | Tested alternative | Other |", "|---|---:|---:|---:|"]
    past = [classify(perspective(replay(old[r["id"]])), agents) for r in legacy]
    for name in agents:
        same = sum(c[name] == r["old"] for c, r in zip(past, legacy))
        alt = sum(c[name] == r["alternative"] for c, r in zip(past, legacy))
        lines.append(f"| {name} | {same} | {alt} | {len(past)-same-alt} |")
    lines.extend(["", "## New examples", "",
                  "Each line shows a source choice and a tested improvement. Percentages estimate making the bid "
                  "under two continuation policies. Other cards may also work. Cases were selected for large "
                  "gaps and cannot measure population error rates.", ""])
    current = {}
    for r in findings:
        if not r["confirmed"]:
            continue
        case = fresh[r["id"]]
        view = perspective(replay(case))
        seat = view.current_player
        choices = classify(view, agents)
        current[r["id"]] = choices
        first, alt = r["choices"][r["source"]], r["alternative"]
        hand = " ".join(card_to_str(c) for c in view.hands[seat])
        trick = " ".join(card_to_str(c) for _, c in view.current_trick) or "on lead"
        lines.extend([f"### {r['id']} · {r['source']} · {card_to_str(first)} → {card_to_str(alt)}", "",
                      f"Hand {hand} · Trump upcard {card_to_str(view.trump_card)} · Bid {view.bids[seat]} · "
                      f"Taken {view.tricks_won[seat]} · Current trick {trick}", ""])
        for k, row in r["tests"].items():
            a, b = (row["exact"][str(c)] for c in (first, alt))
            lines.append(f"- {k} continuation · {a:.1%} → {b:.1%}")
        for card in sorted(set(choices.values())):
            names = ", ".join(k for k, v in choices.items() if v == card)
            lines.append(f"- {card_to_str(card)} chosen by {names}")
        lines.append("")
    with out.with_suffix(".json").open("x") as f:
        json.dump(dict(sha256=hashes, legacy=past, fresh=current), f, indent=2)
    with out.with_suffix(".md").open("x") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--bank", type=Path, default=Path("results/panel-bank-v1"))
    p.add_argument("--model", action="append", nargs=2, metavar=("NAME","PATH"))
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    hashes = {}
    agents = {}
    if args.model:
        for name, path in args.model:
            agents[name] = load(path, hashes)
    else:
        for label, path in [("Original",original), ("V4.8",v48)]:
            for s in (55,56,57,58):
                agents[f"{label} {s}"] = frozen(path(s), f"results/v4-narrow-four/{s}.json", hashes)
        agents["Averaged 64"] = opponents(hashes)["avg"]
    review(args.bank, agents, hashes, args.out)
