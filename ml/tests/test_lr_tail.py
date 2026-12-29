import pytest

from train import linear_schedule, learning_rate_schedule, parse_args
import train_lr_tail as study


@pytest.mark.parametrize("tail,midlate,end", [
    ("linear", 97.5, 30), ("moderate", 132.5, 100),
    ("hold", 165, 165), ("accelerated", 30, 30)])
def test_rates(tail, midlate, end):
    schedule = learning_rate_schedule(20_000_000, tail=tail)
    before = linear_schedule(3e-4, 3e-5)
    for step in range(0, 10_000_001, 8192):
        p = 1-step/20_000_000
        assert schedule(p) == before(p)
    assert [1e6*schedule(p) for p in (1, .5, .25, 0, -.001)] == pytest.approx(
        [300, 165, midlate, end, end])


def test_existing_decay():
    assert learning_rate_schedule(100, 25)(.75) == 3e-5
    with pytest.raises(SystemExit):
        parse_args(["--lr-tail", "hold", "--lr-decay-steps", "100"])


def test_panel_pairs(monkeypatch):
    calls = []
    monkeypatch.setattr(study.subprocess, "run", lambda cmd, check: calls.append(cmd))
    study.panels()
    assert len(calls) == 4
    for label, cmd in zip(study.TAILS, calls):
        assert cmd.count("--pair") == 4
        for seed in study.SEEDS:
            k = cmd.index(str(study.folder(label, seed)/"model_20000000.onnx"))
            assert cmd[k+1] == str(study.folder("linear", seed)/"model_20000000.onnx")
    assert calls[-1].count("--model") == 16
