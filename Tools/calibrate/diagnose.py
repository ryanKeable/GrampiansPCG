"""Diagnose one recipe: keep the start surface, the pre-cap and post-cap heights, the exposed rock, drainage area.
Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/diagnose.py <recipe.json> <out_dir>
Writes diag.npz. Reads no DEM statistics; analysis is done separately (analyse_diag.py).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "Tools" / "sim"), str(ROOT / "Tools")]
import recipe as rcp  # noqa: E402
from finish import finish  # noqa: E402
from loop import run_loop  # noqa: E402
from stack import build_state  # noqa: E402


def crop(a, ring):
    n = a.shape[0]
    return np.ascontiguousarray(np.flipud(a[ring:n - ring, ring:n - ring]))


def main(recipe_path, out_dir, overrides="{}"):
    """overrides (JSON, experiments only): {"dials": {name: value}, "noise_sigma_cells": n}. Never used for tuning."""
    ov = json.loads(overrides)
    if "noise_sigma_cells" in ov:
        import stack
        stack.NOISE_SIGMA_CELLS = ov["noise_sigma_cells"]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rec = rcp.load(recipe_path)
    rcp.validate(rec)
    rng = np.random.default_rng(rec["seed"])
    dials = rcp.resolve(rec, rng)
    dials.update(ov.get("dials", {}))
    st = build_state(dials, rng)
    n = st.grid.number_of_node_rows
    z = st.grid.at_node["topographic__elevation"]
    z0 = z.reshape(n, n).copy()
    k0 = np.asarray(st.lith["K_sp"]).reshape(n, n).copy()
    t = time.time()
    run_loop(st, dials, print)
    zf = z.reshape(n, n).copy()
    kf = np.asarray(st.lith["K_sp"]).reshape(n, n).copy()
    kf[st.granite.reshape(n, n)] = -1  # mark granite
    area = st.grid.at_node["drainage_area"].reshape(n, n).copy()
    post = finish(zf, dials, st.ring)
    np.savez_compressed(out / "diag.npz", z0=crop(z0, st.ring), k0=crop(k0, st.ring), pre=crop(zf, st.ring),
                        post=post, k=crop(kf, st.ring), area=crop(area, st.ring),
                        kcap=dials["kCap"], kbase=dials["kBase"], cap=dials["criticalSlope"],
                        dip=10 + 35 * dials["intensity"], bearing=dials["bearing"])
    print("ok", round(time.time() - t, 1), "s", dials["bearing"])


if __name__ == "__main__":
    main(*sys.argv[1:4])
