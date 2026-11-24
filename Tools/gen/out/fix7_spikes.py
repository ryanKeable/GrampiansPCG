"""Single-cell spikes: cells more than 3 m above all 8 neighbours, and where in the stages they appear. Usage: fix7_spikes.py preset... (e.g. +F7A +F8H +F9B +F11)"""
import ast, sys
sys.path.insert(0, "gen/out")
import numpy as np, fix7_base as fb, fix7_dials
from dataclasses import replace
from relief import generator as g, steps
def spikes(z):
    nb = np.stack([np.roll(np.roll(z, a, 0), b, 1) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b])
    s = (z - nb.max(0)) > 3; s[[0, -1], :] = s[:, [0, -1]] = False
    return s
d = {}
for o in sys.argv[1:]:
    d.update(getattr(fix7_dials, o[1:]) if o.startswith("+") else {o.split("=", 1)[0]: ast.literal_eval(o.split("=", 1)[1])})
r = replace(g.C3_PRESET, seed=42, **{**fb.FIX6, **d})
st = {}; g.generate(r, st)
print("C3", spikes(steps.c3()).sum())
for k in ("fall", "round", "zones", "detail"):
    print(k, spikes(st[k]).sum())
