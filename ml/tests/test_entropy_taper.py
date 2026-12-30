import pytest

from train import entropy_schedule_for, linear_schedule, parse_args


def test_entropy_taper():
    args = ["--initial-entropy", "0.02", "--entropy-decay-steps", "10000000",
            "--timesteps", "20000000"]
    baseline = entropy_schedule_for(parse_args(args))
    taper = entropy_schedule_for(parse_args(args + ["--final-entropy", "0"]))
    original = linear_schedule(.02, .005)
    for step in range(0, 20_008_192, 8192):
        assert baseline(step) == original(1-step/10_000_000)
        if step <= 10_000_000:
            assert taper(step) == baseline(step)
    assert [taper(s) for s in (10_000_000, 15_000_000, 20_000_000, 20_004_864)] == pytest.approx(
        [.005, .0025, 0, 0])
    with pytest.raises(SystemExit):
        parse_args(["--final-entropy", "0"])
    with pytest.raises(SystemExit):
        parse_args(args + ["--final-entropy", "-1"])


def test_external_mean_is_paired_by_deal(tmp_path):
    import json
    from train_entropy_confirm import TABLES, primary
    for i in range(2):
        with (tmp_path/f"{i}.jsonl").open("w") as f:
            for s in (0, 1):
                for table in [*TABLES, "Direct"]:
                    points = 100 if table == "Direct" else i + s
                    print(json.dumps(dict(panel=table, seed=s,
                        A=dict(points=points, win=1, exact=.7),
                        B=dict(points=0, win=0, exact=.6))), file=f)
    report = primary(tmp_path, (71, 72), 0, 2)
    assert report["taper_minus_hold_points"] == {71: .5, 72: 1.5}
    assert report["by_deal"]["delta"]["points"]["mean"] == 1
    with pytest.raises(ValueError):
        primary(tmp_path, (71, 72), 0, 3)
