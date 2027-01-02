"""Read-only sampling of PPO updates and masked legal-action distributions."""
import json
import math
from time import perf_counter

import numpy as np
import torch

from oh_hell.encoding import BID_ACTION_OFFSET, IDX_PHASE, IDX_HAND_SIZE, V1_MAX_HAND_SIZE


def choice_metrics(obs, masks, probabilities, actions=None):
    """Use pre-update policy probabilities. Exclude forced actions from averages."""
    size = np.rint(obs[:, IDX_HAND_SIZE] * V1_MAX_HAND_SIZE).astype(int)
    playing = obs[:, IDX_PHASE] > .5
    legal = masks.sum(axis=1)
    p = probabilities.astype(np.float64)
    entropy = -(p * np.log(np.maximum(p, 1e-300))).sum(axis=1)
    relative = entropy / np.log(np.maximum(legal, 2))
    top = p.max(axis=1)

    def group(rows):
        free = rows & (legal > 1)
        result = dict(decisions=int(rows.sum()), choices=int(free.sum()))
        if free.any():
            result.update(entropy=float(entropy[free].mean()),
                          relative_entropy=float(relative[free].mean()),
                          top_probability=float(top[free].mean()))
        return result

    result = {}
    for name, rows in (("bid", ~playing), ("play", playing)):
        result[name] = group(rows)
        result[name]["by_size"] = {str(k): group(rows & (size == k)) for k in np.unique(size[rows])}
    if actions is not None:
        sampled = actions.reshape(-1).astype(int) - BID_ACTION_OFFSET
        for key, stats in result["bid"]["by_size"].items():
            n = int(key)
            rows = ~playing & (size == n)
            bids = p[rows, BID_ACTION_OFFSET:BID_ACTION_OFFSET+n+1]
            stats.update(sampled_counts=np.bincount(sampled[rows], minlength=n+1).tolist(),
                         greedy_counts=np.bincount(bids.argmax(axis=1), minlength=n+1).tolist(),
                         mean_probabilities=bids.mean(axis=0).tolist())
    return result


class UpdateProbe:
    """Observe PPO's single backward pass, shared clipping and optimizer step."""

    def __init__(self, policy, limit):
        self.limit = limit
        self.groups = {}
        for name, modules in (("actor", (policy.mlp_extractor.policy_net, policy.action_net)),
                              ("critic", (policy.mlp_extractor.value_net, policy.value_net))):
            for module in modules:
                for p in module.parameters():
                    if p.requires_grad:
                        if p in self.groups:
                            raise ValueError("Expected disjoint actor and critic parameters")
                        self.groups[p] = name
        self.parameters = [p for p in policy.parameters() if p.requires_grad]
        if set(self.groups) != set(self.parameters):
            raise ValueError("Unclassified trainable parameters")
        self.raw = {}
        self.steps = []
        self.before = {}
        self.handles = []
        try:
            for p in self.groups:
                self.handles.append(p.register_post_accumulate_grad_hook(self._on_grad))
            self.handles.append(policy.optimizer.register_step_pre_hook(self._before_step))
            self.handles.append(policy.optimizer.register_step_post_hook(self._after_step))
        except Exception:
            self.close()
            raise

    def _on_grad(self, parameter):
        # Record a scalar before PPO modifies .grad in place.
        self.raw[parameter] = parameter.grad.detach().norm()

    @torch.no_grad()
    def _before_step(self, optimizer, args, kwargs):
        # PPO has now clipped gradients, but Adam has not touched the weights.
        self.before = {p: p.detach().clone() for p in self.groups}
        self.after_clip = math.hypot(*(float(p.grad.norm()) for p in self.groups if p.grad is not None))

    @torch.no_grad()
    def _after_step(self, optimizer, args, kwargs):
        row = {}
        for name in ("actor", "critic"):
            params = [p for p, group in self.groups.items() if group == name]
            row[name + "_grad_norm"] = math.hypot(*(self.raw.get(p, 0.) for p in params))
            row[name + "_update_norm"] = math.hypot(*(float((p - self.before[p]).norm()) for p in params))
        # Match the clipper's parameter order and dtype at the threshold.
        raw = [self.raw[p] for p in self.parameters if p in self.raw]
        total = float(torch.stack(raw).norm()) if raw else 0.
        row.update(grad_norm_before_clip=total, grad_norm_after_clip=self.after_clip,
                   grad_scale=min(1., self.after_clip / total) if total else 1.,
                   grad_over_limit=float(total > self.limit),
                   grad_at_limit=float(self.after_clip >= self.limit * .999),
                   actor_under_joint_over=float(row["actor_grad_norm"] <= self.limit < total),
                   update_norm=math.hypot(row["actor_update_norm"], row["critic_update_norm"]))
        self.steps.append(row)
        self.raw.clear()
        self.before.clear()

    def summary(self):
        if not self.steps:
            return {}
        totals = [r["grad_norm_before_clip"] for r in self.steps]
        return dict(optimizer_steps=len(self.steps), grad_norm_p95=float(np.percentile(totals, 95)),
                    grad_norm_max=max(totals),
                    **{k: float(np.mean([r[k] for r in self.steps])) for k in self.steps[0]})

    def close(self):
        for h in self.handles:
            h.remove()
        self.handles.clear()
        self.before.clear()
        self.raw.clear()


class Diagnostics:
    """Sample a complete rollout, then read the logger after its PPO update."""
    def __init__(self, args):
        self.every = args.diagnostics_every
        self.next_step = self.every
        self.first = True
        self.pending = None
        self.probe = None
        self.started = perf_counter()
        self.config = {k: v for k, v in vars(args).items() if k != "save_path"}
        path = args.save_path.with_suffix(".diagnostics.jsonl")
        path.parent.mkdir(parents=True, exist_ok=True)
        # Existing checkpoint names may be reused by local experiments.
        # Never truncate an earlier telemetry file or block a repeat run.
        index = 1
        while True:
            try:
                self.file = path.open("x")
                break
            except FileExistsError:
                index += 1
                path = args.save_path.with_suffix(f".diagnostics-{index}.jsonl")
        print(f"Training diagnostics: {path}", flush=True)

    @torch.inference_mode()
    def before_update(self, model):
        step = model.num_timesteps
        if not self.first and step < self.next_step and step < model._total_timesteps:
            return
        if step >= self.next_step:
            self.next_step = (step // self.every + 1) * self.every
        buf = model.rollout_buffer
        obs = buf.observations.reshape(-1, buf.observations.shape[-1])
        masks = buf.action_masks.reshape(len(obs), -1).astype(bool)
        # No sampling or buffer.get(), which shuffles and consumes the training RNG.
        dist = model.policy.get_distribution(torch.as_tensor(obs, device=model.device),
                                             action_masks=masks)
        probs = dist.distribution.probs.cpu().numpy()
        self.pending = dict(step=step, entropy_coefficient=float(model.ent_coef),
                            **choice_metrics(obs, masks, probs, buf.actions))
        self.pending["bid_entropy_coefficient"] = float(
            model.ent_coef * getattr(model.policy, "bid_entropy_scale", 1.0))
        if self.first:
            self.pending["config"] = dict(self.config, batch_size=model.batch_size,
                n_epochs=model.n_epochs, n_steps=model.n_steps, gamma=model.gamma,
                gae_lambda=model.gae_lambda, max_grad_norm=model.max_grad_norm)
            self.first = False
        self.probe = UpdateProbe(model.policy, model.max_grad_norm)

    def after_update(self, model):
        if self.pending is None:
            return
        self.probe.close()
        self.pending.update(self.probe.summary())
        self.probe = None
        row = self.pending
        self.pending = None
        row["seconds"] = perf_counter() - self.started
        for key in ("learning_rate", "approx_kl", "clip_fraction", "explained_variance",
                    "value_loss", "policy_gradient_loss", "clip_range"):
            value = float(model.logger.name_to_value.get("train/" + key, math.nan))
            row[key] = value if math.isfinite(value) else None
        print(json.dumps(row, allow_nan=False), file=self.file, flush=True)

    def close(self):
        if self.probe is not None:
            self.probe.close()
        self.file.close()
