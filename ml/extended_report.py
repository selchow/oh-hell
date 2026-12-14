"""Render the paired checkpoint reports to Markdown and SVG from ml/."""
import json
from pathlib import Path

from extended_eval import MILESTONES, ROOT, estimate


def paired(a, b):
    delta = estimate([x-y for x, y in zip(a["scores"], b["scores"], strict=True)])
    lo, hi = delta["ci95"]
    return f"{delta['mean']:+.2f} [{lo:+.2f}, {hi:+.2f}]"


def chart(rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" '
           'font-family="system-ui,sans-serif" font-size="14" fill="#203347">',
           '<rect width="900" height="400" fill="#fff"/>',
           '<text x="28" y="32" font-size="20" font-weight="600">Points per match by training step</text>']
    colors = dict(bid_only="#af5100", play_only="#3057b4", full="#007364")
    for i, (name, label) in enumerate(zip(colors, ["Bidder only", "Card player only", "Both phases"])):
        x = 30 + i * 180
        svg.append(f'<path stroke="{colors[name]}" stroke-width="3" d="M{x} 59h22"/>'
                   f'<text x="{x+30}" y="64">{label}</text>')
    for offset, (opp, label) in enumerate([("heuristic", "Three heuristics"), ("v2", "Three V2 bots")]):
        left = 50 + 445 * offset
        svg.append(f'<text x="{left}" y="100" font-weight="600">{label}</text>')
        for tick in range(60, 81, 5):
            y = 340 - 11 * (tick-60)
            svg.append(f'<path d="M{left} {y}h360" stroke="#dfe5ed"/>'
                       f'<text x="{left-26}" y="{y+5}">{tick}</text>')
        for step in [1, 4, 8, 10, 15, 20]:
            svg.append(f'<text x="{left+18*step}" y="365" text-anchor="middle">{step}M</text>')
        for key, color in colors.items():
            points = [(left+18*n, 340-11*(r["tournaments"][opp][key]["score"]["mean"]-60))
                      for n,r in rows.items()]
            coords = " ".join(f"{x},{y:.2f}" for x,y in points)
            svg.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="2.6" fill="none"/>')
            for x,y in points:
                svg.append(f'<circle cx="{x}" cy="{y:.2f}" r="4" fill="{color}" stroke="white"/>')
    svg.append('<text x="28" y="393">Each swap keeps V2 in the other phase. Each point averages 1,000 matched games.</text></svg>')
    (ROOT / "curve.svg").write_text("\n".join(svg))


def main():
    rows = {n: json.loads((ROOT / f"{n}M.json").read_text()) for n in MILESTONES}
    baseline = json.loads((ROOT / "baseline.json").read_text())
    assert all((r["seed"], r["matches"]) == (baseline["seed"], baseline["matches"])
               for r in rows.values())
    chart(rows)
    lines = ["# V3-A with a 20M training schedule", "",
             "![Points per match for all eight checkpoints](curve.svg)", "",
             "[Training log](train.log) · [Frozen baselines](baseline.json) · [Protocol](../../EVALUATION.md#v3-a-extended-schedule)",
             "", "Scores use the same deals throughout. Swap columns use the named checkpoint in just one phase and V2 in the other. Blind hides the flags during inference. Miss rates refer to the full model.", ""]
    for opp, label in [("heuristic", "Three heuristics"), ("v2", "Three V2 bots")]:
        ref = baseline["tournaments"][opp]
        lines += [f"## {label}", "",
                  f"Frozen V2 averaged {ref['v2']['score']['mean']:.2f} and original V3-A averaged {ref['original']['score']['mean']:.2f}.", "",
                  "| Steps | Full | Bidder only | Player only | Blind | Win share | Too many | Too few |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"]
        for n,d in rows.items():
            t = d["tournaments"][opp]
            scores = " | ".join(f"{t[k]['score']['mean']:.2f}" for k in ("full","bid_only","play_only","blind"))
            r = t["full"]["rounds"]
            lines.append(f"| [{n}M]({n}M.json) | {scores} | {t['full']['win_share']['mean']:.2%} | {r['too_many']:.2%} | {r['too_few']:.2%} |")
        final = rows[20]["tournaments"][opp]
        lines += ["", "Paired point differences with approximate 95% intervals over deals", ""]
        for name, other in [("original V3-A", ref["original"]), ("V2", ref["v2"]),
                            ("blind", final["blind"]), *[(f"{n}M",rows[n]["tournaments"][opp]["full"]) for n in (2,10,15)]]:
            lines.append(f"- 20M minus {name} {paired(final['full'],other)}")
        lines += [""]
    lines += ["## Strategy checks", "", "Each rollout forces the lead on the same 2,000 sampled deals. All seats then use that checkpoint. Compare leads within a row. Policy weight is a preference, separate from the observed make rate.", "",
              "| Steps | Optimal opening bids / 2,652 | Ace puzzle | Preferred lead | Weight on 7♥ | Made with preferred | Made with 7♥ |",
              "|---|---:|---|---|---:|---:|---:|"]
    for n,d in rows.items():
        s = d["scenarios"]
        ace, trump = s["cases"][-2:]
        rollout = d["rollouts"][trump["name"]]
        preferred = next(k for k,v in rollout.items() if v["preferred"])
        lines.append(f"| {n}M | {s['opening_bids']['optimal']} | {ace['choice']} | {preferred} | {100*trump['policy_probabilities']['7♥']:.2g}% | {rollout[preferred]['exact']:.2%} | {rollout['7♥']['exact']:.2%} |")
    lines += ["", "A single seed measures one training trajectory. The learning rate decays over 20M steps. Repeated comparisons are exploratory and the intervals do not cover training randomness.", ""]
    (ROOT / "README.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
