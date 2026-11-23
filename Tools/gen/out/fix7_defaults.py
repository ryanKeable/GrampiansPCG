"""Defaults check for round 2: new dials off must rebuild zones_fix1_z.npy (east_up_shape=3) and fix6_hill_z.npy with max diff 0.0."""
import sys
sys.path.insert(0, "gen/out")
from dataclasses import replace
import numpy as np
from relief import generator as g, steps
import fix7_base as fb
r = replace(g.C3_PRESET, seed=42, east_up_shape=3)
print("zones_fix1 max diff", float(np.abs(steps.north_up(r, g.generate(r)).astype(np.float32) - np.load("gen/out/zones_fix1_z.npy")).max()))
print("fix6_hill  max diff", float(np.abs(fb.make().astype(np.float32) - np.load("gen/out/fix6_hill_z.npy")).max()))
