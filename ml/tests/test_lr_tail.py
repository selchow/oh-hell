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


@pytest.mark.parametrize("start", [0.0002, 0.00045])
def test_initial_rate(start):
    schedule = learning_rate_schedule(20_000_000, start=start)
    original = learning_rate_schedule(20_000_000)
    assert [schedule(p) for p in (1, .75, .5)] == pytest.approx(
        [start, (start + .000165)/2, .000165])
    for step in range(0, 20_008_192, 8192):
        if step >= 10_000_000:
            remaining = 1 - step/20_000_000
            assert schedule(remaining) == original(remaining)


@pytest.mark.parametrize("extra", [["--lr-tail", "hold"], ["--lr-decay-steps", "100"]])
def test_incompatible_start(extra):
    with pytest.raises(SystemExit):
        parse_args(["--lr-start", "0.0002", *extra])


def test_start_panels(monkeypatch):
    import train_lr_start as initial
    calls = []
    monkeypatch.setattr(study.subprocess, "run", lambda cmd, check: calls.append(cmd))
    study.panels(tuple(initial.RATES), initial.ROOT, initial.OUTPUT, start=1_390_000)
    assert len(calls) == 3
    for label, cmd in zip(initial.RATES, calls):
        assert str(initial.OUTPUT/f"panel-{label}") in cmd
        assert "1390000" in cmd
        for seed in study.SEEDS:
            k = cmd.index(str(initial.ROOT/label/str(seed)/"model_20000000.onnx"))
            assert cmd[k+1] == str(study.folder("linear", seed)/"model_20000000.onnx")
    assert calls[-1].count("--model") == 12
