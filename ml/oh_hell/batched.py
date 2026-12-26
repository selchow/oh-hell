"""Schedule independent self-play games in waves between learner turns."""
from copy import deepcopy

import numpy as np
from sb3_contrib.common.wrappers import ActionMasker
from stable_baselines3.common.vec_env import DummyVecEnv

from oh_hell.encoding import apply_action
from oh_hell.env import OhHellEnv


class BatchedOpponentVecEnv(DummyVecEnv):
    def __init__(self, env_fns):
        super().__init__(env_fns)
        # Only bypass the mask wrapper, never a reward or observation wrapper.
        self.tables = [e.env if type(e) is ActionMasker else e for e in self.envs]
        if any(type(e) is not OhHellEnv for e in self.tables):
            raise TypeError("Expected OhHellEnv with optional ActionMasker")

    def step_wait(self):
        pending = {}
        for table, action in zip(self.tables, self.actions, strict=True):
            table.begin_step(action)
            table._advance_opponents(pending)

        # Each game can contribute only its current seat. A move may change
        # the winner, next leader, legal moves and every following observation.
        while pending:
            current, pending = pending, {}
            for opponent, group in current.items():
                if len(group) == 1:
                    table, obs, mask = group[0]
                    action = opponent.act(obs, mask, table._rng)
                    apply_action(table.round, action)
                    table._advance_opponents(pending)
                    continue
                observations = np.asarray([row[1] for row in group])
                masks = np.asarray([row[2] for row in group])
                actions = opponent.act_batch(observations, masks)
                for (table, _, _), action in zip(group, actions, strict=True):
                    apply_action(table.round, action)
                    table._advance_opponents(pending)

        # Keep SB3's terminal observation and reset semantics. Initial bids
        # before the learner's first turn still use the standard reset path.
        for i, table in enumerate(self.tables):
            obs, reward, done, _, info = table.finish_step()
            self.buf_rews[i] = reward
            self.buf_dones[i] = done
            info["TimeLimit.truncated"] = False
            if done:
                info["terminal_observation"] = obs
                obs, self.reset_infos[i] = self.envs[i].reset()
            self.buf_infos[i] = info
            self._save_obs(i, obs)
        return self._obs_from_buf(), self.buf_rews.copy(), self.buf_dones.copy(), deepcopy(self.buf_infos)
