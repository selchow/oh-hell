from evaluate_environments import elapsed
from train import parse_args
from train_environments import SEEDS, STEPS, plan


def test_matched_environment_counts():
    jobs = plan()
    assert len(jobs) == 8
    for seed in SEEDS:
        left, right = [parse_args(jobs[f"env{n}-{seed}"]) for n in (8, 32)]
        assert left.n_envs == 8 and right.n_envs == 32
        assert left.save_path != right.save_path
        assert vars(right) == dict(vars(left), n_envs=32, save_path=right.save_path)
        for args in (left, right):
            assert args.seed == seed and args.include_voids and not args.include_counts
            assert args.net_depth == 3 and not args.residual and args.net_width == 384
            assert max(256, 8192 // args.n_envs) * args.n_envs == 8192
            assert args.milestones[-1] == args.timesteps == 20_000_000
            assert all(s % args.n_envs == 0 for s in [args.eval_every, args.snapshot_every, *args.milestones])


def test_elapsed_reads_exact_milestones(tmp_path):
    log = tmp_path / "train.log"
    log.write_text("   step 0 | 1.0s\n" + "".join(
        f"   {step*1000}k | {step}.1s ( 2000 sps)\n" for step in STEPS))
    assert elapsed(log) == {step:step+0.1 for step in STEPS}
