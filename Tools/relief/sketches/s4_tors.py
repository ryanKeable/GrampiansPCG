"""Form 4, tors. Common route (research gaps Q1: Houdini boulders, Gaea Voronoi/Rockscape): cell (Worley) noise, thresholded, times a crest mask.
Today's tors: 150 m cells, carved 0.2 of the cliff deep, only on a 150 m strip west of the cliff top: too small and too thin to see.
Sketch: 200 m cells; the mask covers the cap top and the cliff face (C3's knobs stand out of the face too); joints carved deeper; strength rises
with the crest's height above the floor, so the high end of any ridge gets the knobs and the low end keeps a smooth face (frame-relative, not by
C3 coordinates). Chained on forms 1 and 3."""
from dataclasses import replace

import numpy as np

from .. import generator as g
from .common import sheet
from .s3_cliff import MOV2, PRE2, ns, zones_cap
from .. import forms as f

TOR_CELL_M = 200.0      # [C3] knobs 100-300 m across
TOR_DEPTH = 0.45        # [PH] joints carved this share of the cliff height
TOR_WEST_M = 300.0      # [PH] mask reaches this far west of the cliff top (C3's multi-knob top is about 600 m wide incl. the face)
TOR_REL_LO, TOR_REL_HI = 300.0, 450.0   # [C3, rough] relief (crest over floor) where knobs start / are full: C3's N third ~500 m, S third ~250 m


def zone_detail_tors(r, x, y, Z, z, _zd=g.zone_detail):
    z = _zd(replace(r, tor_share=0.0), x, y, Z, z)                       # everything else as today
    s = x - Z["cl"] + Z["bay"]                                          # m east of the cliff top
    on = np.clip(1 + s / TOR_WEST_M, 0, 1) * (s <= Z["wc"])             # cap top and face
    rel = Z["crest"] - Z["floor"]
    strength = np.clip((rel - TOR_REL_LO) / (TOR_REL_HI - TOR_REL_LO), 0, 1)
    b = g.blocks(np.random.default_rng((r.seed, 16)), x, y, TOR_CELL_M)
    return z - TOR_DEPTH * Z["cliff"] * (1 - b) * on * strength


if __name__ == "__main__":
    z3, zn, zp, zm = sheet("s4_tors", (900, 2300, 2200, 3700), {"steep"},
                           "Form 4 tors: 200 m joint blocks on cap top and face, stronger where the ridge is high (cliff > 30 deg orange)",
                           {"zones": zones_cap, "zone_detail": zone_detail_tors}, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        print(f"{lab:7s} N/S cliff cells {ns(z)[0]:4.2f}")


def round2():
    """Round 2: ramp from relief 250 to 350 m (preset's north 2.2-3.7 km is 330-540 m), joints carved 0.6 of the cliff."""
    global TOR_REL_LO, TOR_REL_HI, TOR_DEPTH
    TOR_REL_LO, TOR_REL_HI, TOR_DEPTH = 250.0, 350.0, 0.6
    z3, zn, zp, zm = sheet("s4_tors_r2", (900, 2300, 2200, 3700), {"steep"},
                           "Form 4 tors, round 2: knobs from 250 m relief, joints 0.6 of the cliff deep (cliff > 30 deg orange)",
                           {"zones": zones_cap, "zone_detail": zone_detail_tors}, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        print(f"{lab:7s} N/S cliff cells {ns(z)[0]:4.2f}")
    return zp


def domes(rng, x, y, s):
    """Rounded knobs: 1 at a jittered cell centre, falling to 0 at 0.5 s (F1 cell noise, Gaea Voronoi 'isolated peaks' form)."""
    gx, gy = np.floor(x / s).astype(int), np.floor(y / s).astype(int)
    ox, oy = gx.min() - 1, gy.min() - 1
    jit = rng.uniform(0.2, 0.8, (2, gy.max() - oy + 2, gx.max() - ox + 2))
    f1 = np.full(x.shape, np.inf)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            cx, cy = gx + dx, gy + dy
            f1 = np.minimum(f1, np.hypot(x - (cx + jit[0, cy - oy, cx - ox]) * s, y - (cy + jit[1, cy - oy, cx - ox]) * s))
    return np.clip(1 - (f1 / (0.5 * s)) ** 2, 0, 1) ** 0.5


def zone_detail_domes(r, x, y, Z, z, _zd=g.zone_detail):
    z = _zd(replace(r, tor_share=0.0), x, y, Z, z)
    s = x - Z["cl"] + Z["bay"]
    on = np.clip(1 + s / TOR_WEST_M, 0, 1) * (s <= Z["wc"])
    strength = np.clip((Z["crest"] - Z["floor"] - TOR_REL_LO) / (TOR_REL_HI - TOR_REL_LO), 0, 1)
    d = domes(np.random.default_rng((r.seed, 16)), x, y, TOR_CELL_M)
    return z - TOR_DEPTH * Z["cliff"] * (1 - d) * on * strength      # ground between knobs weathers down; knob tops keep the crest


def round3():
    global TOR_REL_LO, TOR_REL_HI, TOR_DEPTH
    TOR_REL_LO, TOR_REL_HI, TOR_DEPTH = 250.0, 350.0, 0.5
    z3, zn, zp, zm = sheet("s4_tors_r3", (900, 2300, 2200, 3700), {"steep"},
                           "Form 4 tors, round 3: rounded knobs (F1 cell noise) 200 m apart on cap top and face (cliff > 30 deg orange)",
                           {"zones": zones_cap, "zone_detail": zone_detail_domes}, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        print(f"{lab:7s} N/S cliff cells {ns(z)[0]:4.2f}")
