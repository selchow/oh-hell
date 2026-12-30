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
