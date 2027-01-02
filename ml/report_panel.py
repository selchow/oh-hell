"""Aggregate paired games at the deal level, including repeated training seeds."""
import argparse
import json
from pathlib import Path
from statistics import mean

from oh_hell.evaluation import estimate


def paired(rows, metrics):
    stats = {k: {} for k in ("A", "B", "delta")}
    for metric in metrics:
        a, b = [[mean(row[side][metric] for row in group) for group in rows] for side in ("A", "B")]
        stats["A"][metric] = estimate(a)
        stats["B"][metric] = estimate(b)
        stats["delta"][metric] = estimate([x-y for x, y in zip(a, b)])
    return stats


def bid_table(metadata):
    if not any("bids" in m for m in metadata):
        return []  # Historical panels did not record bids.
    lines = ["", "## Bid coverage by model", "",
             "Counts pool all lineups including both direct seats. Dashes mark illegal bids. "
             "Pair files include exact makes and counts by lineup. A zero is an observation, "
             "not proof a bid is impossible.", "",
             "| Pair | Side | Cards | " + " | ".join(map(str, range(11))) + " |",
             "|---|---|---|" + "---:|"*11]
    notices = []
    for i, meta in enumerate(metadata):
        panels = meta.get("bids", {})
        if len(panels) != 6 or "Direct" not in panels:
            raise ValueError("Incomplete bid coverage")
        for side in ("A", "B"):
            for n in range(1, 11):
                counts = [0]*(n+1)
                for panel, sides in panels.items():
                    hist = sides[side][str(n)]
                    if (len(hist["counts"]) != n+1 or len(hist["made"]) != n+1
                            or sum(hist["counts"]) != meta["deals"]*(2 if panel == "Direct" else 1)
                            or any(not 0 <= m <= c for m, c in zip(hist["made"], hist["counts"]))):
                        raise ValueError("Invalid bid histogram")
                    counts = [a+b for a, b in zip(counts, hist["counts"])]
                if n >= 8:
                    missing = [str(b) for b in (3, 4, 5) if not counts[b]]
                    if missing:
                        notices.append(f"- Pair {i} {side} never bid {', '.join(missing)} "
                                       f"in {sum(counts)} decisions with {n} cards.")
                cells = list(map(str, counts)) + ["–"]*(10-n)
                lines.append(f"| {i} | {side} | {n} | " + " | ".join(cells) + " |")
    if notices:
        lines[4:4] = ["**Unobserved bids in long hands**", "", *notices, ""]
    return lines


def summarize(root):
    files = sorted(root.glob("[0-9]*.jsonl"))
    if not files:
        raise ValueError("No match records")
    pairs, datasets, metadata = [], [], []
    for file in files:
        meta = json.loads(file.with_suffix(".json").read_text())
        metadata.append(meta)
        pairs.append(meta["paths"])
        data = {}
        for line in file.read_text().splitlines():
            row = json.loads(line)
            key = row["panel"], row["seed"]
            if key in data:
                raise ValueError(f"Duplicate {key}")
            data[key] = row
        panels = list(dict.fromkeys(k[0] for k in data))
        if len(panels) != 6 or set(data) != {(p, meta["start"]+i) for p in panels for i in range(meta["deals"])}:
            raise ValueError("Incomplete match records")
        if datasets and data.keys() != datasets[0].keys():
            raise ValueError("Mismatched deal sets")
        datasets.append(data)
    lines = ["# Paired match results", "",
             f"{meta['deals']} deals per lineup, {len(pairs)} model pairs. Win share splits ties. "
             "Margin is points minus the average opponent score. Direct games swap A and B on each deal.",
             "", "| Table | Player | Points | Opponents | Margin | Win share | Exact bids | Points in hands 7–10 |",
             "|---|---|---:|---:|---:|---:|---:|---:|"]
    report = {}
    for panel in panels:
        groups = [[d[k] for d in datasets] for k in data if k[0] == panel]
        metrics = list(groups[0][0]["A"])
        report[panel] = paired(groups, metrics)
        for side in ("A", "B"):
            m = {k: v["mean"] for k,v in report[panel][side].items()}
            lines.append(f"| {panel} | {side} | {m['points']:.2f} | {m['opponents']:.2f} | "
                         f"{m['margin']:+.2f} | {m['win']:.2%} | {m['exact']:.2%} | {m['long']:.2f} |")
    lines.extend(["", "## A minus B", "",
                  "Approximate 95% intervals over deals after averaging fixed pairs and seat swaps per deal. "
                  "These do not cover training-seed uncertainty or adjust for multiple comparisons.", "",
                  "| Table | Points | Margin | Win share (percentage points) | Exact bids (percentage points) |",
                  "|---|---:|---:|---:|---:|"])
    for panel, result in report.items():
        cells = []
        for k in ("points", "margin", "win", "exact"):
            scale = 100 if k in ("win", "exact") else 1
            delta = result["delta"][k]
            lo, hi = delta["ci95"]
            cells.append(f"{scale*delta['mean']:+.2f} [{scale*lo:+.2f}, {scale*hi:+.2f}]")
        lines.append(f"| {panel} | " + " | ".join(cells) + " |")
    lines.extend(bid_table(metadata))
    lines.extend(["", "## Checkpoints", ""])
    for i,(a,b) in enumerate(pairs):
        lines.append(f"- [Pair {i}]({i}.json) · [Records]({i}.jsonl) · A `{a}` · B `{b}`")
    (root/"summary.json").write_text(json.dumps(report, indent=2))
    (root/"README.md").write_text("\n".join(lines)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    summarize(parser.parse_args().output)
