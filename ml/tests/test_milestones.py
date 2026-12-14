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
