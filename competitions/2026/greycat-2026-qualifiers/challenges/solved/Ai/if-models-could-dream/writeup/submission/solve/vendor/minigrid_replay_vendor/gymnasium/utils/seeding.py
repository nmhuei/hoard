from __future__ import annotations

import numpy as np


def np_random(seed=None):
    if seed is None:
        seed = np.random.SeedSequence().entropy
    seed = int(seed)
    return np.random.default_rng(seed), seed
