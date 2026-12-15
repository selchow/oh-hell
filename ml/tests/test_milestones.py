from unittest.mock import Mock

from train import SelfPlayAndEvalCallback


def test_milestones_written_once_after_crossing(tmp_path):
    paths = {7: tmp_path / "run" / "a.zip", 16: tmp_path / "run" / "b.zip"}
    callback = SelfPlayAndEvalCallback(Mock(), (1,), 100, 100, 1, 0,
                                       tmp_path / "best.zip", True, paths)
    callback.model = Mock()
    callback.model.save.side_effect = lambda out: out.write(str(callback.num_timesteps).encode())
    for callback.num_timesteps in [4, 8, 12, 16, 20]:
        assert callback._on_step()
    assert [path.read_bytes() for path in paths.values()] == [b"8", b"16"]
    assert callback.model.save.call_count == 2


def test_long_schedule_matches_control_then_holds():
    import pytest
    from train import linear_schedule
    control = linear_schedule(3e-4, 3e-5)
    extended = linear_schedule(3e-4, 3e-5, 1/3)
    for step in (0, 2, 5, 10, 15, 20, 40, 60):
        assert extended(1 - step / 60) == pytest.approx(control(max(0, 1 - step / 20)))


def test_nondefault_architectures_use_distinct_paths():
    import pytest
    from train import parse_args

    default = parse_args(["--include-voids"])
    deep = parse_args(["--include-voids", "--net-depth", "3"])
    wide = parse_args(["--include-voids", "--net-width", "512"])
    assert len({cfg.save_path for cfg in [default, deep, wide]}) == 3
    with pytest.raises(SystemExit):
        parse_args(["--net-depth", "0"])
