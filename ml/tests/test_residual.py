import pytest
import torch
from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker

from export_onnx import export_actor_to_onnx, verify_onnx_parity
from oh_hell.env import OhHellEnv
from oh_hell.policies import extract_actor_net
from oh_hell.residual import ResidualPair, ResidualPolicy
from train import parse_args
from train_architecture import plan
from train_residual import residual_plan


@pytest.mark.parametrize("depth", [3, 4, 5])
def test_shortcuts_match_initial_weights_and_survive_training(tmp_path, depth):
    env = ActionMasker(OhHellEnv(hand_sizes=(4,), seed=47, include_voids=True),
                       lambda e: e.action_masks())
    arch = dict(pi=[32]*depth, vf=[32]*depth)
    kwargs = dict(seed=47, device="cpu", n_steps=32, batch_size=16, n_epochs=1,
                  policy_kwargs=dict(net_arch=arch))
    plain = MaskablePPO("MlpPolicy", env, **kwargs)
    model = MaskablePPO(ResidualPolicy, env, **kwargs)
    for a, b in zip(plain.policy.parameters(), model.policy.parameters(), strict=True):
        assert torch.equal(a, b)
    mlp = model.policy.mlp_extractor
    for branch in (mlp.policy_net, mlp.value_net):
        assert sum(isinstance(m, ResidualPair) for m in branch) == (depth-1)//2
        x = torch.randn(3, 32)
        torch.testing.assert_close(branch[2](x), x + branch[2].layers(x))
    actor = extract_actor_net(model)
    obs = torch.randn(4, 475)
    before = actor(obs)
    model.learn(64)
    torch.testing.assert_close(before, actor(obs))
    model.save(tmp_path / "policy.zip")
    restored = MaskablePPO.load(tmp_path / "policy.zip", device="cpu")
    result = extract_actor_net(restored)
    assert not torch.equal(before, result(obs))
    torch.testing.assert_close(result(obs), extract_actor_net(model)(obs))
    path = export_actor_to_onnx(result, tmp_path / "policy.onnx")
    verify_onnx_parity(result, path)


def test_residual_plan_only_changes_shortcuts_and_paths():
    controls = plan(True)
    jobs = residual_plan()
    assert len(jobs) == 12
    for name, args in jobs.items():
        ref = parse_args(controls[name])
        run = parse_args(args)
        assert run.residual and not ref.residual
        assert str(run.save_path) == f"checkpoints/residual/{name}/model.zip"
        assert vars(run) == dict(vars(ref), residual=True, save_path=run.save_path)
    with pytest.raises(SystemExit):
        parse_args(["--residual", "--net-depth", "2"])
    assert parse_args(["--net-depth", "3", "--residual"]).save_path != parse_args(["--net-depth", "3"]).save_path
