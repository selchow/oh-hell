"""Grouped CPU simulation for a single synchronous MaskablePPO learner."""
from __future__ import annotations

import multiprocessing as mp
import pickle
import traceback

import numpy as np
import torch
from stable_baselines3.common.vec_env import VecEnv

from oh_hell.env import OhHellEnv


def _serve(conn, config, pool, start, size, seed, buffers):
    """Only the parent updates weights. Each worker owns its games and snapshot history."""
    try:
        torch.set_num_threads(1)
        torch.manual_seed(seed + 1_000_003 * (start + 1))
        tables = [OhHellEnv(**config, seed=seed + i * 101, opponent_sampler=pool.sample_policy)
                  for i in range(start, start + size)]
        obs, masks, actions, rewards, dones = [
            np.frombuffer(buf, dtype=dtype).reshape(shape)[start:start+size]
            for buf, dtype, shape in buffers
        ]
        while True:
            command, data = conn.recv()
            if command == "close":
                break
            if command == "step":
                ended = []
                for i, table in enumerate(tables):
                    state, rewards[i], terminated, truncated, info = table.step(int(actions[i]))
                    done = terminated or truncated
                    dones[i] = done
                    if done:
                        info["TimeLimit.truncated"] = truncated and not terminated
                        info["terminal_observation"] = state
                        state, reset_info = table.reset()
                        ended.append((i, info, reset_info))
                    obs[i] = state
                    masks[i] = table.action_masks()
                result = ended
            elif command == "reset":
                result = []
                for i, (s, options) in enumerate(data):
                    obs[i], info = tables[i].reset(seed=s, options=options)
                    masks[i] = tables[i].action_masks()
                    result.append(info)
            elif command == "snapshot":
                pool.append_snapshot(pickle.loads(data))
                result = len(pool.snapshots)
            elif command == "get":
                result = [getattr(t, data) for t in tables]
            elif command == "has":
                result = all(hasattr(t, data) for t in tables)
            elif command == "call":
                name, args, kwargs, indices = data
                result = [getattr(tables[i], name)(*args, **kwargs) for i in indices]
            elif command == "set":
                name, value, indices = data
                for i in indices:
                    setattr(tables[i], name, value)
                result = None
            else:
                raise ValueError(command)
            conn.send((True, result))
    except EOFError:
        pass
    except Exception:
        conn.send((False, traceback.format_exc()))
    finally:
        conn.close()


class GroupedVecEnv(VecEnv):
    """Contiguous game groups share buffers. Pipe replies signal completed writes."""

    def __init__(self, count, workers, config, pool, seed):
        if not 1 <= workers <= count:
            raise ValueError("Choose between one worker and one per environment")
        self.closed = self.waiting = False
        self.connections, self.processes, self.groups = [], [], []
        ctx = mp.get_context("spawn")
        example = OhHellEnv(**config)
        self.buffers = []

        def allocate(dtype, *shape):
            buf = ctx.RawArray("B", int(np.prod(shape)) * np.dtype(dtype).itemsize)
            self.buffers.append((buf, dtype, shape))
            return np.frombuffer(buf, dtype=dtype).reshape(shape)

        self.obs = allocate(np.float32, count, *example.observation_space.shape)
        self.masks = allocate(np.bool_, count, example.action_space.n)
        self.actions = allocate(np.int64, count)
        self.rewards = allocate(np.float32, count)
        self.dones = allocate(np.bool_, count)
        try:
            for w in range(workers):
                start, end = count*w//workers, count*(w+1)//workers
                parent, child = ctx.Pipe()
                proc = ctx.Process(target=_serve, daemon=True,
                                   args=(child, config, pool, start, end-start, seed, self.buffers))
                proc.start()
                child.close()
                self.connections.append(parent)
                self.processes.append(proc)
                self.groups.append(slice(start, end))
            super().__init__(count, example.observation_space, example.action_space)
        except BaseException:
            self.close()
            raise

    def _send(self, command, parts):
        if self.closed or self.waiting:
            raise RuntimeError("Environment closed or step pending")
        for conn, part in zip(self.connections, parts, strict=True):
            conn.send((command, part))

    def _receive(self):
        replies = []
        for conn in self.connections:
            if not conn.poll(120):
                raise TimeoutError("Simulation worker did not reply within 120 seconds")
            ok, value = conn.recv()
            if not ok:
                raise RuntimeError(value)
            replies.append(value)
        return replies

    def _broadcast(self, cmd, data):
        self._send(cmd, [data]*len(self.groups))
        return self._receive()

    def publish(self, snapshot, expected_size):
        # Plain pickle copies immutable CPU weights once per snapshot without
        # exposing live learner tensors or creating per-tensor file handles.
        sizes = self._broadcast("snapshot", pickle.dumps(snapshot, protocol=5))
        if any(size != expected_size for size in sizes):
            raise RuntimeError("Opponent pools out of sync")

    def reset(self):
        self._send("reset", [list(zip(self._seeds[g], self._options[g])) for g in self.groups])
        self.reset_infos = sum(self._receive(), [])
        self._reset_seeds()
        self._reset_options()
        return self.obs.copy()

    def step_async(self, actions):
        if self.waiting:
            raise RuntimeError("Step pending")
        self.actions[:] = np.asarray(actions).reshape(self.num_envs)
        self._send("step", [None]*len(self.groups))
        self.waiting = True

    def step_wait(self):
        if not self.waiting:
            raise RuntimeError("No step pending")
        ended = self._receive()
        self.waiting = False
        infos = [{"TimeLimit.truncated": False} for _ in range(self.num_envs)]
        for group, rows in zip(self.groups, ended):
            for offset, info, reset_info in rows:
                i = group.start + offset
                infos[i].update(info)
                self.reset_infos[i] = reset_info
        # SB3 stores the previous observations after calling step.
        return self.obs.copy(), self.rewards.copy(), self.dones.copy(), infos

    def has_attr(self, attr_name):
        return all(self._broadcast("has", attr_name))

    def get_attr(self, attr_name, indices=None):
        if not self.has_attr(attr_name):
            raise AttributeError(attr_name)
        values = sum(self._broadcast("get", attr_name), [])
        return [values[i] for i in self._get_indices(indices)]

    def _local(self, indices):
        return [[i-g.start for i in indices if g.start <= i < g.stop] for g in self.groups]

    def set_attr(self, attr_name, value, indices=None):
        self._send("set", [(attr_name, value, ids) for ids in self._local(self._get_indices(indices))])
        self._receive()

    def env_method(self, method_name, *args, indices=None, **kwargs):
        indices = list(self._get_indices(indices))
        if method_name == "action_masks" and not args and not kwargs:
            if self.closed or self.waiting:
                raise RuntimeError("Environment closed or step pending")
            return list(self.masks[indices])
        groups = self._local(indices)
        self._send("call", [(method_name, args, kwargs, ids) for ids in groups])
        values = {g.start+i: v for g, ids, rows in zip(self.groups, groups, self._receive())
                  for i, v in zip(ids, rows)}
        return [values[i] for i in indices]

    def env_is_wrapped(self, wrapper_class, indices=None):
        return [False for _ in self._get_indices(indices)]

    def close(self):
        if self.closed:
            return
        self.closed = True
        for conn in self.connections:
            try:
                conn.send(("close", None))
            except OSError:
                pass
        for proc, conn in zip(self.processes, self.connections):
            proc.join(timeout=2)
            if proc.is_alive():
                proc.terminate()
                proc.join(timeout=2)
            conn.close()
