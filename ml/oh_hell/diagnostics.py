"""Read-only sampling of PPO updates and masked legal-action distributions."""
import json
import math
from time import perf_counter

import numpy as np
import torch

from oh_hell.encoding import IDX_PHASE, IDX_HAND_SIZE, V1_MAX_HAND_SIZE


def choice_metrics(obs, masks, probabilities):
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
    return result


class Diagnostics:
    """Sample a complete rollout, then read the logger after its PPO update."""
    def __init__(self, args):
        self.every = args.diagnostics_every
        self.next_step = self.every
        self.first = True
        self.pending = None
        self.hook = None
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
                            **choice_metrics(obs, masks, probs))
        if self.first:
            self.pending["config"] = dict(self.config, batch_size=model.batch_size,
                n_epochs=model.n_epochs, n_steps=model.n_steps, gamma=model.gamma,
                gae_lambda=model.gae_lambda, max_grad_norm=model.max_grad_norm)
            self.first = False
        self.norms = []
        self.hook = model.policy.optimizer.register_step_pre_hook(self._observe_gradients)

    def _observe_gradients(self, optimizer, args, kwargs):
        # PPO clips immediately before optimizer.step(), so these are post-clip norms.
        norms = [p.grad.detach().norm() for g in optimizer.param_groups for p in g["params"]
                 if p.grad is not None]
        if norms:
            self.norms.append(float(torch.stack(norms).norm()))

    def after_update(self, model):
        if self.pending is None:
            return
        self.hook.remove()
        self.hook = None
        row = self.pending
        self.pending = None
        row["seconds"] = perf_counter() - self.started
        for key in ("learning_rate", "approx_kl", "clip_fraction", "explained_variance",
                    "value_loss", "policy_gradient_loss", "clip_range"):
            value = float(model.logger.name_to_value.get("train/" + key, math.nan))
            row[key] = value if math.isfinite(value) else None
        if self.norms:
            row["grad_norm_after_clip"] = float(np.mean(self.norms))
            row["grad_at_limit"] = float(np.mean(np.array(self.norms) >= model.max_grad_norm * .999))
        print(json.dumps(row, allow_nan=False), file=self.file, flush=True)

    def close(self):
        if self.hook is not None:
            self.hook.remove()
        self.file.close()
