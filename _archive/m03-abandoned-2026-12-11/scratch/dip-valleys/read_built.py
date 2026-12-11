"""The built valleys read exactly as C3's (measure.read on the 20 m block mean, 04's crest tracker).
Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/read_built.py <tag> -> out/<tag>/read.json"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path.cwd()))
from measure import read  # noqa: E402

D = Path(__file__).resolve().parent / "out" / sys.argv[1]
res = {}
for s in (42, 101, 202, 303):
    z = np.load(D / f"seed{s}.npz")["z"]
    r = read(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)))
    sp = np.array(r["spacing_m"])
    r["spacing_cv"] = round(float(sp.std() / sp.mean()), 2) if len(sp) > 1 else None
    res[s] = r
    print(s, {k: v for k, v in r.items() if k != "valleys"})
(D / "read.json").write_text(json.dumps(res, indent=1))
