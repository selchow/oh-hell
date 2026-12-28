import json

import pytest

import depth_followup as runner
import train_compact_scorer as compact
import train_scorer_depth as depth
import train_strategy_depth as strategy
import train_full_scorer as full
from train import parse_args


@pytest.mark.parametrize("study,control,change", [
    (full, "d1", {"card_depth": 2}),
    (full, "d2", {"card_width": 256}),
    (strategy, "d1", {"net_depth": 2}),
    (compact, "d2", {"card_width": 96}),
])
def test_followup_settings(tmp_path, monkeypatch, study, control, change):
    monkeypatch.setattr(depth, "ROOT", tmp_path)
    original = depth.plan()
    (tmp_path/"plan.json").write_text(json.dumps(original))
    jobs = study.plan()
    assert len(jobs) == 2
    for seed in depth.ORDER:
        args = parse_args(jobs[f"{study.LABEL}-{seed}"])
        ref = parse_args(original[f"{control}-{seed}"])
        assert args.save_path != ref.save_path
        assert vars(args) == dict(vars(ref), save_path=args.save_path, **change)


def test_strategy_gate(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(compact, "ROOT", tmp_path)
    monkeypatch.setattr(compact, "plan", lambda: {"a": [], "b": []})
    (tmp_path/"results").mkdir()
    (tmp_path/"results/scorercompact.log").write_text("Completed compact panels\n")
    codes = tmp_path/"exit-codes.json"
    codes.write_text('{"a":0,"b":1}')
    with pytest.raises(ValueError):
        strategy.wait_for_compact()
    codes.write_text('{"a":0,"b":0}')
    strategy.wait_for_compact()


def test_strategy_panel(monkeypatch):
    commands = []
    monkeypatch.setattr(runner.subprocess, "run", lambda cmd, check: commands.append(cmd))
    runner.panels(strategy.ROOT, strategy.OUTPUT, strategy.LABEL, ("d1",))
    panel, tactics = commands
    assert panel.count("--pair") == 2
    assert tactics.count("--model") == 4
    for seed in depth.ORDER:
        i = panel.index(str(strategy.ROOT/strategy.LABEL/str(seed)/"model_20000000.onnx"))
        assert panel[i+1] == str(depth.ROOT/"d1"/str(seed)/"model_20000000.onnx")


def test_full_scorer_waits_for_both_strategy_runs_and_panels(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(strategy, "ROOT", tmp_path)
    monkeypatch.setattr(strategy, "plan", lambda: {"a": [], "b": []})
    (tmp_path/"results").mkdir()
    log = tmp_path/"results/strategydepth.log"
    log.write_text("Starting a\n")
    monkeypatch.setattr(full, "sleep", lambda _: log.write_text("Completed strategy panels\n"))
    codes = tmp_path/"exit-codes.json"
    codes.write_text('{"a":0}')
    with pytest.raises(ValueError):
        full.wait_for_strategy()
    codes.write_text('{"a":0,"b":0}')
    full.wait_for_strategy()


@pytest.mark.parametrize("label,seed", [("strategy2", 58), ("combined", 55)])
def test_confirmation_panel_excludes_control_seed(monkeypatch, tmp_path, label, seed):
    import train_strategy_confirm as study
    commands = []
    monkeypatch.setattr(study.subprocess, "run", lambda cmd, check: commands.append(cmd))
    study.panels(label, tmp_path)
    assert len(commands) == len(study.controls(label)) + 1
    for cmd in commands[:-1]:
        assert int(cmd[cmd.index("--opponent-seed")+1]) not in study.GROUPS[label]
        assert cmd.count("--pair") == 2
        assert str(study.ROOT/label/str(seed)/"model_20000000.onnx") in cmd
