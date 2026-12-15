"""Crest split, try check: new heights vs try 4 (out/try4, saved from 66f7a29's code).
Run from Tools/: ../.pgen-venv/Scripts/python.exe ../.scratch/crest-split/diff.py
Writes out/split/seed<N>.npz and out/diff.json."""
import json
from pathlib import Path

import numpy as np

from pgen import build
from pgen.shape import X

OUT = Path(__file__).resolve().parent / "out"
res = {}
for s in (42, 101, 202, 303):
    z, xc, h, info = build(s)
    (OUT / "split").mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / "split" / f"seed{s}.npz", z=z, xc=xc, h=h)
    (OUT / "split" / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
    t = np.load(OUT / "try4" / f"seed{s}.npz")
    d = z - t["z"]
    u = X[None, :] - xc[:, None]
    moved = np.abs(d) > 0.01
    res[s] = {
        "crest_line_same": bool(np.array_equal(xc, t["xc"])),
        "west_max_abs_m": float(np.abs(d[u < 0]).max()),
        "east_max_abs_m": float(np.abs(d[u >= 0]).max()),
        "east_mean_signed_m": float(d[u >= 0].mean()),
        "moved_over_1cm_reach_east_m": float(u[moved].max()) if moved.any() else 0.0,
        "peak_east_s_n": info["peak_east_s_n"],
        "try4_east_s_n": [w / 3 for w in info["cliff_width_s_n"]],
    }
    print(s, res[s])
(OUT / "diff.json").write_text(json.dumps(res, indent=1))
