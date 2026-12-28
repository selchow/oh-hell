import json

from train import parse_args
import train_encoder_screen as study


def test_encoder_only_changes(tmp_path, monkeypatch):
    monkeypatch.setattr(study.control, "ROOT", tmp_path)
    original = study.control.plan()
    (tmp_path/"plan.json").write_text(json.dumps(original))
    jobs = study.plan()
    assert len(jobs) == 8
    assert set(study.SHAPES.values()) == {(32, 1), (48, 1), (32, 2), (48, 2)}
    for label, (width, depth) in study.SHAPES.items():
        for seed in (55, 56):
            a = parse_args(jobs[f"{label}-{seed}"])
            ref = parse_args(original[f"strategy2-{seed}"])
            assert vars(a) == dict(vars(ref), suit_width=width, suit_depth=depth, save_path=a.save_path)
            assert str(a.save_path) == str(study.ROOT/label/str(seed)/"model.zip")


def test_encoder_panel_and_tactics(monkeypatch):
    commands = []
    monkeypatch.setattr(study.subprocess, "run", lambda cmd, check: commands.append(cmd))
    for label in study.SHAPES:
        study.panel(label)
        assert commands[-1].count("--pair") == 2
        for seed in study.SEEDS:
            suffix = f"{seed}/model_20000000.onnx"
            i = commands[-1].index(str(study.ROOT/label/suffix))
            assert commands[-1][i+1] == str(study.BASELINE/suffix)
    study.tactics()
    assert commands[-1].count("--model") == 10
