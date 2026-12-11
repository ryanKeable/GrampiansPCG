"""The only place the generator makes random generators (the Seed ban, Tools/pgen/ruff.toml).

Each stream is keyed by name, so changing one item never moves another. The numbers are the
crest test's item numbers (2026-12-11), kept so its Seeds make the same heights.
"""

import numpy as np

STREAMS = {
    "crest.line": 1,  # the crest's planform
    "crest.height": 2,  # the trend along the crest and the peaks on it
    "crest.section": 3,  # the cross-section swept along the crest
    "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
    "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
    "valley.line": 6,  # the creek's line: start, bearing, bends
    "dip.place": 7,  # the dip-slope valleys: depth, width, length, splay, snake per saddle
}


def stream(seed: int, name: str) -> np.random.Generator:
    return np.random.default_rng([seed, STREAMS[name]])
