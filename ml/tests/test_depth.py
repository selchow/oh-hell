import json
from pathlib import Path

import evaluate_architecture as evaluation
import train_architecture as training


def test_fresh_matched_depth_plan():
    jobs = training.plan(True)
    assert len(jobs) == 16
    paths = set()
    for seed in (47, 48, 49, 50):
        variants = []
        for depth in range(2, 6):
            args = jobs[f"d{depth}-{seed}"].copy()
            assert args[args.index("--seed")+1] == str(seed)
            assert args[args.index("--net-width")+1] == "384"
            assert args.pop(args.index("--net-depth")+1) == str(depth)
            path = args.pop(args.index("--save-path")+1)
            assert path == f"checkpoints/depth/d{depth}-{seed}/model.zip"
            paths.add(path)
            variants.append(args)
        assert all(v == variants[0] for v in variants)
    assert len(paths) == 16


def test_depth_summary_and_historical_report():
    folder = Path(__file__).resolve().parents[1] / "results/architecture"
    reports = [json.loads((folder / f"{seed}.json").read_text()) for seed in training.SEEDS]
    # Preserve the historical report verbatim outside the added outcomes section.
    current = evaluation.summary(reports)
    before, added = current.split("\n## Final match outcomes\n")
    metrics, after = added.split("\n## Middle trump / ace discard")
    assert "| Points per match | Win share | Bid accuracy |" in metrics
    assert before + "\n## Middle trump / ace discard" + after == (folder / "README.md").read_text()
    for r in reports:
        for t in r["tournaments"].values():
            t.update(d2=t["control"], d3=t["deep"], d4=t["wide"], d5=t["control"])
        for k in training.DEPTH_SHAPES:
            r["scenarios"][k] = r["scenarios"]["control"]
            r["milestones"][k] = r["milestones"]["deep"]
    summary = evaluation.summary(reports, True)
    assert "5×384" in summary and "5−2" in summary
    assert summary.count("| d5 |") == 4
