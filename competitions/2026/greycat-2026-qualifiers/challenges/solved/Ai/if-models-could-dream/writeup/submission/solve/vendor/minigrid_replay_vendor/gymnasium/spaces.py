from __future__ import annotations


class Space:
    def __class_getitem__(cls, _item):
        return cls

    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs
        from .utils import seeding

        self.np_random, self.np_random_seed = seeding.np_random(kwargs.get("seed"))

    def seed(self, seed=None):
        from .utils import seeding

        self.np_random, self.np_random_seed = seeding.np_random(seed)
        return [self.np_random_seed]


class Discrete(Space):
    def __init__(self, n):
        super().__init__(n)
        self.n = n


class Box(Space):
    def __init__(self, low, high, shape=None, dtype=None):
        super().__init__(low, high, shape=shape, dtype=dtype)
        self.low = low
        self.high = high
        self.shape = shape
        self.dtype = dtype


class Dict(Space):
    def __init__(self, spaces):
        super().__init__(spaces)
        self.spaces = spaces


class Text(Space):
    def __init__(self, max_length, charset=None):
        super().__init__(max_length, charset=charset)
        self.max_length = max_length
        self.charset = charset
