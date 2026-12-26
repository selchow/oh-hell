"""Render comparable tournament outcomes from saved training-seed reports."""
import argparse
import json
from pathlib import Path
from statistics import mean


def outcome_table(reports, labels=None, title="Final match outcomes"):
    """Average each metric across seeds, keeping opponents and candidates separate."""
    first = reports[0]["tournaments"]
    keys = list(next(iter(first.values())))
    if any(set(r["tournaments"]) != set(first) or
           any(set(table) != set(keys) for table in r["tournaments"].values())
           for r in reports):
        raise ValueError("Use the same candidate and opponent lineups for every seed")
    seeds = [r["training_seed"] for r in reports]
    if len(set(seeds)) != len(seeds):
        raise ValueError("Expected one report per training seed")
    lines = ["", f"## {title}", "",
             (f"Training seed {seeds[0]}. " if len(seeds) == 1 else
              f"Training seeds {', '.join(map(str, seeds))}, weighted equally. ") +
             "Compare models facing the same three opponents. Tied winners split credit. "
             "Bid accuracy is the fraction of rounds where tricks taken equal the bid.", "",
             "| Opponents | Model | Points per match | Win share | Bid accuracy |",
             "|---|---|---:|---:|---:|"]
    for opp in first:
        for key in (labels or keys):
            rows = [r["tournaments"][opp][key] for r in reports]
            points = mean(row["score"]["mean"] for row in rows)
            wins = mean(row["win_share"]["mean"] for row in rows)
            exact = mean(row["rounds"]["exact"] for row in rows)
            name = labels[key] if labels else key
            lines.append(f"| {opp} | {name} | {points:.2f} | {wins:.2%} | {exact:.2%} |")
    return lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reports", nargs="+", type=Path)
    args = parser.parse_args()
    print("\n".join(outcome_table([json.loads(p.read_text()) for p in args.reports])))
