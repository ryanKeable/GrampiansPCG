"""Req 5: Seed 42 run again at 200 steps, compared with the saved first run. python -m erosion.determinism"""
import time
import numpy as np
from .gate import OUT
from .model import Params, run

t = time.time()
r = run(Params(seed=42, steps=200), log=lambda *_: None)
d = np.load(OUT / "seed42_steps200.npz")
print("wall s", round(time.time() - t, 1), "identical:", bool(np.array_equal(r["z"], d["z"])), "max abs diff", float(np.abs(r["z"] - d["z"]).max()))
