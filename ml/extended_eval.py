"""Evaluate extended checkpoints on paired deals. Run from ml/."""
import argparse
import json
import time
from pathlib import Path

from evaluate import load
from oh_hell.evaluation import OnnxAgent, estimate, play, round_stats
from oh_hell.scenarios import evaluate, replay, rollouts
from phase_swap import SplitAgent

ROOT = Path("results/extended")
MODELS = Path("checkpoints/extended")
MILESTONES = (1, 2, 4, 6, 8, 10, 15, 20)
SEED = 930000
MATCHES = 1000


def summarize(results, references):
    scores = [r.score for r in results]
    return dict(scores=scores, score=estimate(scores), win_share=estimate([r.win for r in results]),
                rounds=round_stats([row for r in results for row in r.rounds]),
                paired={k: estimate([a - b for a, b in zip(scores, ref, strict=True)])
                        for k, ref in references.items()})


def checkpoint(label, path, wait):
    if not wait:
        return
    while not path.exists() or str(path) not in (ROOT / "train.log").read_text():
        time.sleep(15)
    print("Ready:", label, flush=True)


def run(label, wait):
    output = ROOT / f"{label}.json"
    if output.exists():
        return
    hashes = {}
    v2 = load("v2", hashes)
    original = load("v3a", hashes)
    report = dict(seed=SEED, matches=MATCHES, sha256=hashes, tournaments={})
    if label == "baseline":
        agents = {"v2": v2, "original": original}
        candidate = original
    else:
        path = MODELS / f"v3a_{int(label[:-1]) * 1000000}.zip"
        checkpoint(label, path, wait)
        from export_onnx import export_checkpoint
        onnx = path.with_suffix(".onnx")
        report["max_logit_error"], _ = export_checkpoint(path, onnx)
        candidate = load(str(onnx), hashes)
        agents = dict(full=candidate, blind=OnnxAgent(candidate.policy, hide_voids=True),
                      bid_only=SplitAgent(candidate, v2), play_only=SplitAgent(v2, candidate))
    cases = json.loads(Path("scenarios.json").read_text())
    report["scenarios"] = evaluate({label: candidate}, cases, 800000)[label]
    report["simulation"] = dict(seed=800000, samples=2000)
    report["rollouts"] = {c["name"]: rollouts(replay(c), candidate, 2000, 800000)
                          for c in cases if c.get("simulate")}
    for opponent in ("heuristic", "v2"):
        bot = load(opponent, hashes)
        refs = {}
        if label != "baseline":
            baseline = json.loads((ROOT / "baseline.json").read_text())
            assert baseline["sha256"] == {k: hashes[k] for k in ("v2", "v3a")}
            assert (baseline["seed"], baseline["matches"]) == (SEED, MATCHES)
            refs = {k: v["scores"] for k, v in baseline["tournaments"][opponent].items()}
            if label not in ("1M", "2M"):
                early = json.loads((ROOT / "2M.json").read_text())
                refs["2M"] = early["tournaments"][opponent]["full"]["scores"]
        table = report["tournaments"][opponent] = {}
        for name, agent in agents.items():
            results = [play(agent, bot, SEED + i, i % 4) for i in range(MATCHES)]
            table[name] = summarize(results, refs)
            if name == "full":
                refs["full"] = table[name]["scores"]
        print(label, opponent, {k: r["score"]["mean"] for k, r in table.items()}, flush=True)
    tmp = output.with_suffix(".tmp")
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    tmp.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wait", action="store_true", help="Follow the active trainer log")
    args = parser.parse_args()
    for name in ["baseline", *(f"{n}M" for n in MILESTONES)]:
        run(name, args.wait)
