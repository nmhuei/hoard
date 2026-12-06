"""Tiny gymnasium stub sufficient for MiniGrid-LockedRoom-v0 replay."""

from __future__ import annotations

from . import spaces


class Env:
    metadata = {}
    np_random = None
    np_random_seed = None

    def reset(self, *, seed=None, options=None):
        if seed is not None or self.np_random is None:
            from .utils import seeding

            self.np_random, self.np_random_seed = seeding.np_random(seed)


class Wrapper:
    def __init__(self, env):
        self.env = env
        self.unwrapped = getattr(env, "unwrapped", env)
        self.action_space = getattr(env, "action_space", None)
        self.observation_space = getattr(env, "observation_space", None)

    def reset(self, **kwargs):
        return self.env.reset(**kwargs)

    def step(self, action):
        return self.env.step(action)

    def __getattr__(self, name):
        return getattr(self.env, name)


class ObservationWrapper(Wrapper):
    def observation(self, obs):
        return obs

    def reset(self, **kwargs):
        obs, info = self.env.reset(**kwargs)
        return self.observation(obs), info

    def step(self, action):
        obs, reward, terminated, truncated, info = self.env.step(action)
        return self.observation(obs), reward, terminated, truncated, info


class ActionWrapper(Wrapper):
    def action(self, action):
        return action

    def step(self, action):
        return self.env.step(self.action(action))


class _Logger:
    def warn(self, *args, **kwargs):
        return None


logger = _Logger()
