from train import parse_args
from train_architecture import plan as depth_plan
from train_long import plan
from train_residual import residual_plan


def test_long_runs_preserve_matched_controls():
    jobs = plan()
    assert list(jobs) == ["plain3-51", "residual5-51", "plain3-52", "residual5-52"]
    for label, args in jobs.items():
        cfg = parse_args(args)
        residual = label.startswith("residual5")
        ref = parse_args(residual_plan()["d5-47"] if residual else depth_plan(True)["d3-47"])
        assert cfg.seed == int(label.split("-")[1])
        assert cfg.timesteps == 60_000_000 and cfg.lr_decay_steps == ref.timesteps
        assert cfg.milestones == ref.milestones + [30_000_000, 40_000_000, 50_000_000, 60_000_000]
        assert str(cfg.save_path) == f"checkpoints/long60/{label}/model.zip"
        assert {k for k in vars(cfg) if getattr(cfg,k) != getattr(ref,k)} == {
            "timesteps", "lr_decay_steps", "milestones", "seed", "save_path"}
