import json

import pytest

import train_encoder_confirm as study
from train import parse_args


def test_matched_encoder_jobs(monkeypatch, tmp_path):
    recipes = {}
    for module, seeds in [(study.strategy, study.NEW), (study.screen.control, study.OLD)]:
        root = tmp_path/str(seeds[0])
        root.mkdir()
        monkeypatch.setattr(module, "ROOT", root)
        saved = {f"strategy2-{s}": ["--seed", str(s), "--suit-policy", "--net-depth", "2",
                 "--net-width", "96", "--card-width", "256", "--save-path", "baseline.zip"]
                 for s in seeds}
        monkeypatch.setattr(module, "plan", lambda saved=saved: saved)
        (root/"plan.json").write_text(json.dumps(saved))
        recipes.update(saved)
    jobs = study.plan()
    assert len(jobs) == len({parse_args(args).save_path for args in jobs.values()}) == 10
    for key, args in jobs.items():
        label, seed = key.split("-")
        a = parse_args(args)
        ref = parse_args(recipes[f"strategy2-{seed}"])
        w, d = study.SHAPES[label]
        assert vars(a) == dict(vars(ref), suit_width=w, suit_depth=d, save_path=a.save_path)


def test_confirmation_pairs(monkeypatch):
    calls = []
    monkeypatch.setattr(study.subprocess, "run", lambda cmd, check: calls.append(cmd))
    study.panel("e32", "plain", study.OLD + study.NEW)
    assert calls[0].count("--pair") == 4
    for seed in study.OLD + study.NEW:
        root = study.ROOT if seed in study.NEW else study.screen.ROOT
        i = calls[0].index(str(root/"e32"/str(seed)/"model_20000000.onnx"))
        assert calls[0][i+1] == f"checkpoints/multicore/workers4-{seed}/model_20000000.onnx"
    study.panel("e32", "e64", study.NEW)
    assert calls[1][calls[1].index("--opponent-seed")+1] == "56"
    study.tactics()
    assert calls[2].count("--model") == 16


def test_queue_gate(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    (tmp_path/"results").mkdir()
    log = tmp_path/"results/encoderscreen.log"
    log.write_text("Waiting")
    monkeypatch.setattr(study.screen, "ROOT", tmp_path)
    monkeypatch.setattr(study.screen, "plan", lambda: {"run": []})
    monkeypatch.setattr(study, "sleep", lambda _: log.write_text("Completed encoder screen\n"))
    codes = tmp_path/"exit-codes.json"
    codes.write_text('{"run":1}')
    with pytest.raises(ValueError):
        study.wait_for_screen()
    codes.write_text('{"run":0}')
    study.wait_for_screen()


def test_boundary_panel_and_plan(tmp_path, monkeypatch):
    import train_encoder_boundary as boundary
    previous = {f"{name}-{seed}": ["--suit-width", name[1:], "--save-path", "original.zip"]
                for name in ("e32", "e16") for seed in study.seeds(name)}
    monkeypatch.setattr(study, "ROOT", tmp_path)
    monkeypatch.setattr(study, "plan", lambda: previous)
    (tmp_path/"plan.json").write_text(json.dumps(previous))
    jobs = boundary.plan()
    assert len(jobs) == 6
    for key, args in jobs.items():
        label, seed = key.split("-")
        assert args == ["--suit-width", label[1:], "--save-path", str(boundary.ROOT/label/seed/"model.zip")]
    calls = []
    monkeypatch.setattr(boundary.subprocess, "run", lambda cmd, check: calls.append(cmd))
    boundary.panel("e16", "e32", study.OLD + study.NEW)
    for seed in study.OLD + study.NEW:
        a, b = ((tmp_path, study.screen.ROOT) if seed in study.OLD else (boundary.ROOT, tmp_path))
        idx = calls[0].index(str(a/"e16"/str(seed)/"model_20000000.onnx"))
        assert calls[0][idx+1] == str(b/"e32"/str(seed)/"model_20000000.onnx")
    boundary.tactics()
    assert calls[1].count("--model") == 12
