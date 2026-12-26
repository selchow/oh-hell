from train import parse_args
from train_depth60 import DEPTHS, SEEDS, STEPS, plan


def test_plain_depth_schedule():
    jobs = plan()
    assert len(jobs) == 6
    assert list(jobs) == ["d3-63", "d4-63", "d5-63", "d5-64", "d4-64", "d3-64"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 6
    for seed in SEEDS:
        base = parse_args(jobs[f"d3-{seed}"])
        assert base.seed == seed and base.net_width == 384 and not base.residual
        assert base.n_envs == 32 and base.sim_workers == 4 and base.include_voids
        assert base.milestones == [s * 1_000_000 for s in STEPS]
        assert base.milestones[-1] == base.timesteps == 60_000_000
        assert base.lr_decay_steps == 20_000_000 and base.entropy_decay_steps == 10_000_000
        for depth in DEPTHS:
            args = parse_args(jobs[f"d{depth}-{seed}"])
            assert vars(args) == dict(vars(base), net_depth=depth, save_path=args.save_path)
