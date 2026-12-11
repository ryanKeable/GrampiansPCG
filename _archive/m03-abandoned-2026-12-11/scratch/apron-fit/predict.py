"""The page's prediction from the Seed data: each Seed's own relief (crest line less saddle level
less the creek's height, smoothed as the sweep does), by thirds, through the fit2 model at share
0.5. Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/apron-fit/predict.py
Writes out/predict.json."""
import json
from pathlib import Path

import numpy as np

from pgen import crest, valley
from pgen.shape import slow

out = {}
for s in (42, 101, 202, 303):
    ln, vl = crest.line(s), valley.line(s, valley.Dials())
    R = slow(lambda v: np.maximum(ln.trend(v) - ln.B - vl.low(v), 20))
    d = {}
    for name, sl in (("S", slice(267, 400)), ("mid", slice(133, 267)), ("N", slice(0, 133))):
        Rm = float(np.median(R[sl]))
        ah = 0.5 * Rm
        d[name] = {"relief_m": round(Rm), "apron_w_m": round(ah / np.tan(np.radians(14.3 - 0.0173 * (Rm - ah))))}
    d["widening_m"] = d["N"]["apron_w_m"] - d["S"]["apron_w_m"]
    out[s] = d
(Path(__file__).parent / "out" / "predict.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
