import numpy as np
import pytest
import torch

from evaluate_suit_average import ACTIONS, OBS
from oh_hell.env import OhHellEnv
from oh_hell.policies import extract_actor_net
from oh_hell.suit_policy import SuitPolicy
from train import parse_args


@pytest.mark.parametrize("pool", [False, True])
def test_v4_symmetry_and_gradient(pool):
    env = OhHellEnv(include_voids=True)
    policy = SuitPolicy(env.observation_space, env.action_space, lambda _: .001,
                        net_arch=dict(pi=[384]*3, vf=[384]*3), suit_max=pool)
    actor = extract_actor_net(policy, clone=False)
    trunk = actor.policy_net
    used = torch.cat((trunk.indices.flatten(), trunk.globals_idx))
    assert torch.equal(used.sort().values, torch.arange(475))
    obs = torch.rand(16, 475)
    logits = actor(obs)
    value = policy.predict_values(obs)
    torch.testing.assert_close(actor(obs[0]), logits[0])
    for ids, undo in zip(OBS, ACTIONS):
        renamed = obs[:, ids]
        torch.testing.assert_close(actor(renamed)[:, undo], logits)
        torch.testing.assert_close(policy.predict_values(renamed), value, atol=2e-6, rtol=1e-5)
    (logits.square().mean() + value.square().mean()).backward()
    for name, param in policy.named_parameters():
        assert param.grad is not None and param.grad.isfinite().all() and param.grad.abs().sum() > 0, name


def test_v4_settings():
    assert not parse_args([]).suit_policy
    args = parse_args(["--suit-policy", "--net-depth", "3"])
    assert args.include_voids and args.version == "v4"
    for extra in ("--residual", "--include-history", "--include-counts"):
        with pytest.raises(SystemExit):
            parse_args(["--suit-policy", extra])


@pytest.mark.parametrize("pool", [False, True])
@pytest.mark.parametrize("card_depth", [1, 2, 3])
def test_exported_v4_symmetry(tmp_path, pool, card_depth):
    from export_onnx import export_actor_to_onnx
    from oh_hell.evaluation import OnnxPolicy
    env = OhHellEnv(include_voids=True)
    policy = SuitPolicy(env.observation_space, env.action_space, lambda _: .001,
                        net_arch=dict(pi=[32]*3, vf=[32]*3), suit_max=pool, card_depth=card_depth)
    policy.save(tmp_path/"depth.pt")
    policy = SuitPolicy.load(tmp_path/"depth.pt", device="cpu")
    assert len(policy.mlp_extractor.policy_net.refine) == 2 * (card_depth - 1)
    actor = extract_actor_net(policy)
    session = OnnxPolicy(export_actor_to_onnx(actor, tmp_path/"test.onnx")).session
    obs = np.random.default_rng(3).random((8,475),dtype=np.float32)
    logits = actor(torch.from_numpy(obs)).detach().numpy()
    for idx, undo in zip(OBS, ACTIONS):
        result = session.run(["logits"], {"obs": obs[:, idx]})[0]
        np.testing.assert_allclose(result[:, undo], logits, atol=1e-6)


def test_v4_plan_only_changes_policy_and_paths():
    import train_v4 as study
    controls = study.control.plan()
    for seed, args in study.plan().items():
        a = parse_args(controls[f"workers4-{seed}"])
        b = parse_args(args)
        assert b.save_path != a.save_path
        assert vars(b) == dict(vars(a), version="v4", suit_policy=True, save_path=b.save_path)


@pytest.mark.parametrize("suit,card", [(128, 128), (64, 256), (128, 256)])
@pytest.mark.parametrize("depth", [1, 2])
def test_custom_widths_keep_symmetry_and_reload(tmp_path, suit, card, depth):
    env = OhHellEnv(include_voids=True)
    policy = SuitPolicy(env.observation_space, env.action_space, lambda _: .001,
                        net_arch=dict(pi=[32]*3, vf=[32]*3), suit_width=suit, card_width=card, suit_depth=depth)
    policy.save(tmp_path/"custom.pt")
    loaded = SuitPolicy.load(tmp_path/"custom.pt", device="cpu")
    assert len(loaded.mlp_extractor.policy_net.encoder) == 2 * depth
    assert loaded.mlp_extractor.policy_net.encoder[0].out_features == suit
    assert loaded.action_net.cards.in_features == card
    obs = torch.rand(8, 475)
    expected = extract_actor_net(policy)(obs)
    actor = extract_actor_net(loaded)
    for idx, undo in zip(OBS, ACTIONS):
        torch.testing.assert_close(actor(obs[:, idx])[:, undo], expected)
        torch.testing.assert_close(loaded.predict_values(obs[:, idx]), policy.predict_values(obs),
                                   rtol=1e-5, atol=2e-6)


def test_wider_scorer_changes_only_card_width_and_output():
    import train_card_width as study
    baseline = study.base.plan()
    for name, args in study.plan().items():
        a = parse_args(baseline[name])
        b = parse_args(args)
        assert a.card_width == 128 and b.save_path != a.save_path
        assert vars(b) == dict(vars(a), card_width=256, save_path=b.save_path)


def test_wider_encoder_changes_only_suit_width_and_output():
    import train_suit_width as study
    baseline = study.prior.plan()
    for name, args in study.plan().items():
        a = parse_args(baseline[name])
        b = parse_args(args)
        assert b.save_path != a.save_path
        assert a.suit_width == 64 and b.card_width == 256
        assert vars(b) == dict(vars(a), suit_width=128, save_path=b.save_path)


def test_v4_screen_single_changes():
    import train_v4_screen as study
    jobs = study.plan()
    assert list(jobs) == ["deep-55", "compact-55", "compact-56", "deep-56"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 4
    for name, args in jobs.items():
        variant, seed = name.split("-")
        a = parse_args(study.prior.plan()[seed])
        b = parse_args(args)
        assert a.suit_depth == 1 and a.net_width == 384 and b.save_path != a.save_path
        changed = dict(suit_depth=2) if variant == "deep" else dict(net_width=256)
        assert vars(b) == dict(vars(a), save_path=b.save_path, **changed)


def test_pooling_plan():
    import train_v4_pool as study
    with pytest.raises(SystemExit):
        parse_args(["--suit-max"])
    for seed, args in study.plan().items():
        a = parse_args(study.screen.plan()[f"compact-{seed}"])
        b = parse_args(args)
        assert not a.suit_max and a.save_path != b.save_path
        assert vars(b) == dict(vars(a), save_path=b.save_path, suit_max=True)


def test_pooling_inputs_and_reload(tmp_path):
    env = OhHellEnv(include_voids=True)
    policy = SuitPolicy(env.observation_space, env.action_space, lambda _: .001,
                        net_arch=dict(pi=[32]*3, vf=[32]*3), suit_max=True)
    policy.save(tmp_path/"pool.pt")
    loaded = SuitPolicy.load(tmp_path/"pool.pt", device="cpu")
    obs = torch.rand(8, 475)
    for trunk in (loaded.mlp_extractor.policy_net, loaded.mlp_extractor.value_net):
        suits = trunk.encoder(obs[..., trunk.indices])
        expected = torch.cat((suits[:, 0], suits[:, 1:].sum(1), suits[:, 1:].max(1).values,
                              obs[:, trunk.globals_idx]), dim=-1)
        captured = []
        hook = trunk.strategy.register_forward_pre_hook(lambda _, inputs: captured.append(inputs[0]))
        trunk(obs)
        hook.remove()
        torch.testing.assert_close(captured[0], expected)


def test_pool_extension_matches_initial_settings():
    import train_v4_extend as study
    jobs = study.plan()
    assert list(jobs) == ["compact-57", "summax-57", "summax-58", "compact-58"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 4
    for key, args in jobs.items():
        variant, seed = key.split("-")
        ref = study.pool.plan()["55"] if variant == "summax" else study.screen.plan()["compact-55"]
        a, b = parse_args(ref), parse_args(args)
        assert b.save_path != a.save_path
        assert vars(b) == dict(vars(a), seed=int(seed), save_path=b.save_path)


def test_pool_extension_waits_for_evaluation(tmp_path, monkeypatch):
    import train_v4_extend as study
    log = tmp_path / "progress.log"
    monkeypatch.setattr(study, "LOG", log)
    monkeypatch.setattr(study.pool, "ROOT", tmp_path)
    (tmp_path / "exit-codes.json").write_text('{"55": 0, "56": 0}')
    log.write_text("Completed seed 55\n56 exit 0\n")
    assert not study.ready()
    log.write_text("Completed seed 55\n56 exit 0\nCompleted seed 56\n")
    assert study.ready()


def test_strategy_width_screen():
    import train_v4_strategy as study
    jobs = study.plan()
    assert list(jobs) == ["w192-55", "w128-55", "w128-56", "w192-56"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 4
    for name, args in jobs.items():
        width, seed = name.split("-")
        control = parse_args(study.screen.plan()[f"compact-{seed}"])
        candidate = parse_args(args)
        assert candidate.save_path != control.save_path
        assert vars(candidate) == dict(vars(control), net_width=int(width[1:]),
                                       save_path=candidate.save_path)


def test_narrow_strategy_plan():
    import train_v4_narrow as study
    jobs = study.plan()
    assert list(jobs) == ["w128-57", "w128-58", "w96-55", "w64-55", "w64-56", "w96-56"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 6
    baseline = parse_args(study.prior.plan()["w128-55"])
    for job, args in jobs.items():
        width, seed = job.split("-")
        candidate = parse_args(args)
        assert candidate.save_path != baseline.save_path
        assert vars(candidate) == dict(vars(baseline), seed=int(seed), net_width=int(width[1:]),
                                       save_path=candidate.save_path)


def test_width_confirmation_matches_screen():
    import train_v4_confirm as study
    jobs = study.plan()
    assert list(jobs) == ["w96-57", "w64-57", "w64-58", "w96-58"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 4
    for job, args in jobs.items():
        width, seed = job.split("-")
        ref = parse_args(study.narrow.plan()[f"{width}-55"])
        candidate = parse_args(args)
        assert candidate.save_path != ref.save_path
        assert vars(candidate) == dict(vars(ref), seed=int(seed), save_path=candidate.save_path)


def test_scorer_width_only_changes_scorer_and_output():
    import train_v4_scorer as study
    jobs = study.plan()
    assert list(jobs) == ["card128-55", "card384-55", "card512-55",
                          "card512-56", "card384-56", "card128-56"]
    assert len({parse_args(args).save_path for args in jobs.values()}) == 6
    for job, args in jobs.items():
        width, seed = job.split("-")
        ref = parse_args(study.controls.narrow.plan(study.BASELINE)[f"w96-{seed}"])
        candidate = parse_args(args)
        assert ref.card_width == 256 and ref.net_width == 96 and ref.suit_width == 64
        assert candidate.save_path != ref.save_path
        assert vars(candidate) == dict(vars(ref), card_width=int(width[4:]),
                                       save_path=candidate.save_path)


def test_scorer_depth_budget_and_controls():
    import train_scorer_depth as study
    controls = study.prior.controls.narrow.plan(study.prior.BASELINE)
    jobs = study.plan()
    assert len(jobs) == 6
    for name, args in jobs.items():
        a = parse_args(args)
        ref = parse_args(controls[f"w96-{a.seed}"])
        assert vars(a) == dict(vars(ref), card_width=a.card_width, card_depth=a.card_depth,
                               save_path=a.save_path)
        assert name == f"d{a.card_depth}-{a.seed}"
        w = a.card_width
        params = (64 + 96 + 2 + 13) * w + 13 + (a.card_depth - 1) * (w + 1) * w
        assert abs(params / 44813 - 1) < .02
    for args in (["--card-depth", "2"], ["--suit-policy", "--card-depth", "0"]):
        with pytest.raises(SystemExit):
            parse_args(args)


def test_bid_entropy_weights_only_bid_gradients():
    env = OhHellEnv(include_voids=True)
    policy = SuitPolicy(env.observation_space, env.action_space, lambda _: .001)
    obs = torch.rand(4, 475)
    obs[:, 0] = torch.tensor([0., 1., 0., 1.])
    masks = torch.zeros(4, 63, dtype=torch.bool)
    masks[::2, 52:56] = True
    masks[1::2, :4] = True
    a = torch.tensor([52, 0, 54, 2])
    v, lp, entropy = policy.evaluate_actions(obs, a, masks)
    policy.bid_entropy_scale = 4.
    v2, lp2, weighted = policy.evaluate_actions(obs, a, masks)
    torch.testing.assert_close(v2, v)
    torch.testing.assert_close(lp2, lp)
    torch.testing.assert_close(weighted, entropy * torch.tensor([4., 1., 4., 1.]))
    param = (policy.action_net.bids.bias, policy.action_net.cards.bias)
    expected = torch.autograd.grad((entropy[::2].sum()*4 + entropy[1::2].sum()), param)
    torch.testing.assert_close(torch.autograd.grad(weighted.sum(), param), expected)
