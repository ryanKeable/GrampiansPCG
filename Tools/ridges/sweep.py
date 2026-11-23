"""Diagnostic only: measure the 12 gating attributes for one dial set, no files written. Prints one JSON line.
Run (cwd Tools/): .venv/Scripts/python.exe -m ridges.sweep '<json of dials>'"""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

from .model import Params, draw_ridges, erode
from .run import GATE

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "landforms"))
import measure as m  # noqa: E402

SCHEMA = json.loads((Path(__file__).resolve().parents[2] / "Resources/Schemas/landforms/c3-ranges.schema.json").read_text())
RANGE = {k: (d["minimum"], d["maximum"]) for el in SCHEMA["properties"]["attributes"]["properties"].values()
         for k, d in el["properties"].items() if "minimum" in d}

if __name__ == "__main__":
    p = replace(Params(), **json.loads(sys.argv[1]))
    z = erode(p, draw_ridges(p), fractions=(1.0,), log=lambda *_: None)[1.0]
    a = m.summarise(m.measure_field(np.flipud(z)))["attributes"]
    v = {k: a[el][k] for k, el in GATE.items()}
    ok = {k: x is not None and RANGE[k][0] <= x <= RANGE[k][1] for k, x in v.items()}
    span = {k: RANGE[k][1] - RANGE[k][0] for k in v if RANGE[k][1] > RANGE[k][0]}
    margin = min((min(v[k] - RANGE[k][0], RANGE[k][1] - v[k]) / s, k) for k, s in span.items() if v[k] is not None)
    print(json.dumps({"n": sum(ok.values()), "fail": [k for k in ok if not ok[k]], "v": v, "margin": [round(margin[0], 3), margin[1]]}))
