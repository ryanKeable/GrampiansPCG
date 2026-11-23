"""Writes the final files from the saved 200-step field (the main run). python -m erosion.finalise"""
import numpy as np
from .gate import OUT
from .outputs import write_outputs

d = np.load(OUT / "seed42_steps200.npz")
write_outputs(d["z"], OUT / "final_seed42")
print(sorted(p.name for p in (OUT / "final_seed42").iterdir()))
