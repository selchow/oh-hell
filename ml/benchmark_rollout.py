"""Short plain-three CPU measurements. Only patches the current benchmark process."""
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch
import torch
import numpy as np
from stable_baselines3.common.vec_env import DummyVecEnv
from oh_hell import env
from oh_hell.policies import SB3PolicyWrapper
from train import MaskablePPO, parse_args, train

BATCH = 8192


def measure(mode, seed, batches=3, *, environments=None, workers=0, preload=None, suit_policy=False):
    timing = Counter()
    counts = Counter()
    active = False
    original = SB3PolicyWrapper.act

    def timed(fn, key):
        def record(*args, **kwargs):
            if not active:
                return fn(*args, **kwargs)
            start = perf_counter()
            result = fn(*args, **kwargs)
            timing[key] += perf_counter() - start
            return result
        return record

    def act(self, obs, action_mask, rng):
        if mode == "profile" and active:
            counts["neural"] += 1
            counts["forced"] += int(np.count_nonzero(action_mask) == 1)
        if mode in ("skip", "preserve", "skip32") and np.count_nonzero(action_mask) == 1:
            if mode == "preserve" and not self.deterministic:
                return int(torch.multinomial(torch.from_numpy(action_mask).float(), 1).item())
            return int(action_mask.argmax())
        return original(self, obs, action_mask, rng)

    class Measured(MaskablePPO):
        def __init__(self, *args, **kwargs):
            if environments is not None:
                # The trainer normally floors this at 256. Test a fixed
                # 8192-sample rollout even at 64 environments.
                assert BATCH % environments == 0
                kwargs["n_steps"] = BATCH // environments
            super().__init__(*args, **kwargs)

        def collect_rollouts(self, env, callback, *args, **kwargs):
            nonlocal active
            if preload is not None and self.num_timesteps == 0:
                preload(self, callback)
            active = self.num_timesteps >= BATCH
            return timed(super().collect_rollouts, "rollout")(env, callback, *args, **kwargs)

        def train(self):
            return timed(super().train, "update")()

    with TemporaryDirectory() as directory:
        from contextlib import ExitStack
        root = Path(directory)
        args = parse_args(["--include-voids", "--net-depth", "3", "--seed", str(seed),
                           "--n-envs", str(environments or (32 if mode.endswith("32") else 8)),
                           "--timesteps", str((batches+1)*BATCH), "--snapshot-every", str(BATCH),
                           "--eval-every", "200000", "--eval-rounds", "1",
                           "--initial-entropy", "0.02", "--entropy-decay-steps", str((batches+1)*BATCH//2),
                           "--save-path", str(root / "model.zip")])
        if suit_policy:
            args.suit_policy = True
            args.version = "v4"
        with ExitStack() as stack:
            args.sim_workers = workers
            if preload is not None:
                args.snapshot_every = 100_000
            if mode == "batched":
                args.batch_opponents = True
            if mode not in ("fast", "batched"):
                # Reproduce the original baseline and profiling variants.
                stack.enter_context(patch.object(SB3PolicyWrapper, "forced_action", None))
            if mode == "profile":
                for obj, name in [(env,"encode_observation"),(env,"encode_action_mask"),
                                  (env,"apply_action"),(DummyVecEnv,"step_wait")]:
                    stack.enter_context(patch.object(obj, name, timed(getattr(obj,name),name)))
                stack.enter_context(patch.object(SB3PolicyWrapper,"act",timed(act,"opponent")))
            elif mode in ("skip","preserve","skip32"):
                stack.enter_context(patch.object(SB3PolicyWrapper,"act",act))
            with (root/"log").open("w") as log, redirect_stdout(log):
                model = train(args, Measured)
        digest = sha256()
        for tensor in model.policy.state_dict().values():
            digest.update(tensor.detach().numpy().tobytes())
        steps = batches*BATCH
        return dict(mode=mode, seed=seed, environments=args.n_envs, steps=steps, seconds=timing, counts=counts,
                    sps=steps/(timing["rollout"]+timing["update"]), sha256=digest.hexdigest())


if __name__ == "__main__":
    import sys
    with Path(sys.argv[1]).open("x") as out:
        for seed, modes in [(53, ["profile","base","preserve","skip","base32","skip32"]),
                            (54, ["skip32","base32","skip","preserve","base"])]:
            for mode in modes:
                row = measure(mode, seed)
                print(json.dumps(row), file=out, flush=True)
                print(seed,mode,round(row["sps"]),row["sha256"][:10],flush=True)
