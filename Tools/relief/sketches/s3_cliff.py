"""Form 3, cliff band. Cause (checked): the cliff-share drift plus the crest-height drift take the cliff to about 1 m at 2.4-2.8 km N.
Method sketched (strata tools: a cap rock of some thickness under the crest, Houdini terrace tilt idea, Gaea Stratify): the cliff is the cap's
thickness, which varies but never thins below a floor share of the relief. The crest stays; the apron top drops to meet the thicker cliff.
Chained on form 1's eased relief, as the plan would build it."""
import numpy as np

from .. import generator as g
from .common import MOVED, PRESET, sheet, step5
from .s1_crest import MOV, PRE, zones_eased
from .. import forms as f

CAP_MIN_SHARE = 0.25    # [C3, rough] lowest cliff share in C3's five bands is 0.27; the cap never thins below this share of the relief
EASE = 15.0             # [PH] m, softness of the floor


def zones_cap(r, v, _z=zones_eased):
    out = _z(r, v)
    rel = np.maximum(out["crest"] - out["floor"], 1.0)
    lo = CAP_MIN_SHARE * rel
    cliff = lo + EASE * np.logaddexp(0, (out["cliff"] - lo) / EASE)
    cliff = np.minimum(cliff, rel)
    out["wc"] = cliff / np.tan(np.radians(r.cliff_deg))
    out["wa"] = np.maximum(out["wa"] - (out["wc"] - out["cliff"] / np.tan(np.radians(r.cliff_deg))), g.CELL)   # toe stays
    out["cliff"] = cliff
    return out


def ns(z):
    m = f.marks(z)
    return f.numbers(z, m)["cliff_cells_north_over_south"], m["steep"]


if __name__ == "__main__":
    z3, zn, zp, zm = sheet("s3_cliff", (800, 3200, 0, 4000), {"crest", "steep", "edge"},
                           "Form 3 cliff: cap never thinner than 0.25 of the relief (cliff > 30 deg orange)", {"zones": zones_cap}, preset=PRE, moved=MOV)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        r, st = ns(z)
        rows = st.any(1)
        band = (f.Y > 800) & (f.Y < 3800)
        print(f"{lab:7s} N/S cliff cells {r:4.2f}  rows 0.8-3.8 km with no cliff cell: {int((band & ~rows).sum())}")


# Round 2: the 32 deg cliff sits 2 deg over the 30 deg mark, so detail noise flips rows in and out (checked: row max slope 30-35 deg at every stage).
# C3's 32 is drop over band width, an average; its faces are steeper in parts. Cap face drawn at CLIFF2_DEG, toe unchanged (apron takes the rest).
from dataclasses import replace  # noqa: E402
CLIFF2_DEG = 38.0       # [PH] between C3's band average (32) and talus-free sandstone faces; picked so noise does not cross 30
PRE2, MOV2 = replace(PRE, cliff_deg=CLIFF2_DEG), replace(MOV, cliff_deg=CLIFF2_DEG)


def round2():
    z3, zn, zp, zm = sheet("s3_cliff_r2", (800, 3200, 0, 4000), {"crest", "steep", "edge"},
                           "Form 3 cliff, round 2: cap never thinner than 0.25 of relief, face drawn at 38 deg", {"zones": zones_cap}, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        r, st = ns(z)
        band = (f.Y > 800) & (f.Y < 3800)
        print(f"{lab:7s} N/S cliff cells {r:4.2f}  rows 0.8-3.8 km with no cliff cell: {int((band & ~st.any(1)).sum())}  face N {f.numbers(z, f.marks(z))['face_width_north_m']:.0f} S {f.numbers(z, f.marks(z))['face_width_south_m']:.0f}")
