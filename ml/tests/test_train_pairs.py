from train import parse_args
from train_pairs import commands


def test_matched_runs_have_distinct_outputs_and_consistent_schedules(tmp_path):
    plan = dict(commands(tmp_path, [43, 44], 20_000_000))
    configs = [parse_args(args) for args in plan.values()]
    assert [c.seed for c in configs] == [43, 43, 44, 44]
    assert [c.initial_entropy for c in configs] == [None, 0.02, None, 0.02]
    assert [c.entropy_decay_steps for c in configs] == [None, 10_000_000, None, 10_000_000]
    assert len({c.save_path.parent for c in configs}) == 4
    for config in configs:
        assert config.include_voids and config.ent_coef == 0.005
        assert config.milestones == [config.timesteps] == [20_000_000]
