"""Throwaway sketches of three base options for the author's step-4 choice (handoff m03-procgen-relief-2). NOT the generator.
Pre-erosion only: erosion's hardness lookup still assumes the straight section, so eroding these would mix two models.
Each option: one main ridge, no thrust copy, crest falling south, bending axis. Detail and wander as generator.generate (same Seed order).
Run from Tools/: .venv/Scripts/python.exe -m relief.survey_scratch.base_options
"""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy import ndimage

TOOLS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOOLS))
from relief import batch, generator as gen, noise, schema  # noqa: E402
from forces.model import Dials  # noqa: E402

R0 = gen.Recipe(forces=Dials(dip_deg=25.0, n_thrusts=0))   # no thrust: one hard-layer edge (crest at 1760 m east)
S_NORTH, S_SOUTH = 15.0, 5.0     # [C3 ring, rough] axis bearing (deg east of north) at the Patch's north and south edges
EAST_UP_M = 150.0                # [PH] east upland stands this far above the floor at the east edge
FLOOR_N_M, FLOOR_S_M = 500.0, 1000.0  # [C3 rough] option B: flat floor width at the north and south edges (survey: 700-750 N, 970 S)
DIP_W_M = 1500.0                 # [PH] west dip slope width, crest to plain


def axis_bend(v):
    """East offset (m) of the crest line at v metres north of the centre: bearing goes linearly from S_SOUTH to S_NORTH."""
    ts, tn = np.tan(np.radians(S_SOUTH)), np.tan(np.radians(S_NORTH))
    return v * (ts + tn) / 2 + v * v / 2 * (tn - ts) / 4000


def profile(u, v, r, floor_w):
    """Height across the ridge: u = m east of the crest. West: dip slope to the plain. East: scarp, then floor_w of flat floor, then a gentle rise."""
    crest = r.crest_m + r.crest_fall_m_per_km * v / 1000
    floor = r.floor_m + r.floor_fall_m_per_km * v / 1000
    west = floor + (crest - floor) * np.clip(1 + u / DIP_W_M, 0, 1) ** r.dip_shape
    scarp = floor + (crest - floor) * np.clip(1 - u / r.scarp_w_m, 0, 1)
    rise = floor + EAST_UP_M * np.clip((u - r.scarp_w_m - floor_w) / 2000, 0, 1)
    return np.where(u < 0, west, np.maximum(scarp, rise))


def sketch(option, seed):
    r = replace(R0, seed=seed)
    rng = np.random.default_rng(seed)
    x, y = gen._grid(r)
    v = y - 2000.0
    wander = r.wander_m * noise.smooth1d(rng, v.ravel(), r.wander_len_m).reshape(v.shape)
    wob = r.wobble_m * noise.smooth1d(rng, v.ravel(), r.wobble_len_m).reshape(v.shape)
    if option == "A":      # rock-led: the one hard-layer edge from Tools/forces, swept along the bending axis
        x0, bend, floor_w = gen.crest_positions(r)[0] - 2000, axis_bend(v), 0.0
    elif option == "B":    # shape-led: same axis, a drawn flat strike valley that widens south
        x0, bend, floor_w = -700.0, axis_bend(v), FLOOR_S_M + (FLOOR_N_M - FLOOR_S_M) * (v + 2000) / 4000
    else:                  # C, Seed-led: the axis wanders by Seeded low-frequency noise (direction differs per Seed)
        x0, floor_w = gen.crest_positions(r)[0] - 2000, 0.0
        bend = 600.0 * noise.smooth1d(rng, v.ravel(), 5000.0).reshape(v.shape)   # [PH] 600 m over 5 km
    u = (x - 2000.0) - (x0 + bend + wander)
    z = profile(u, v, r, floor_w) + wob * (u < r.scarp_w_m)
    z = ndimage.gaussian_filter(z, r.round_m / gen.CELL, mode="nearest")
    xw, yw = noise.warp(rng, x, y, r.warp_m, r.warp_len_m)
    z = z + 0.5 * r.detail_m * noise.ridged(rng, xw, yw, r.detail_len_m, r.detail_octaves)
    return np.flipud(gen.crop(r, z))[:200, :200]   # north-up 200 x 200, as the schema expects


if __name__ == "__main__":
    from ridges.c3ref import load_c3
    out = TOOLS / "data" / "relief_out" / "base_options"
    out.mkdir(parents=True, exist_ok=True)
    res, fields, tags = {}, {"C3": load_c3()}, {}
    for opt in "ABC":
        for s in gen.SEEDS:
            z = sketch(opt, s)
            res[f"{opt} s{s}"] = schema.check_directional(z)
            if s == 42:
                fields[f"{opt} s42"] = z
    old = np.flipud(np.asarray(__import__("PIL.Image", fromlist=["Image"]).open(schema.GEN42_REJECTED)).astype(float) / 65535 * 1000.0)[:200, :200]
    res["current s42"] = schema.check_directional(old)
    fields = {"C3": fields["C3"], "current s42": old, **{k: v for k, v in fields.items() if k != "C3"}}
    for k in fields:
        if k != "C3":
            tags[k] = f"({sum(x['pass'] for x in res[k].values())}/12 rows)"
    batch.sheet(fields, tags, out, "Base options A, B, C (Seed 42, before erosion) beside C3 and the current base")
    (out / "scores.json").write_text(json.dumps(res, indent=1, default=float))
    rows = list(res["A s42"])
    print(f"{'row':24s}" + "".join(f"{k:>13s}" for k in res))
    for row in rows:
        print(f"{row:24s}" + "".join(f"{res[k][row]['value']:11.3g}{'  ' if res[k][row]['pass'] else ' X'}" for k in res))
    print("passing:", {k: sum(x["pass"] for x in v.values()) for k, v in res.items()})
