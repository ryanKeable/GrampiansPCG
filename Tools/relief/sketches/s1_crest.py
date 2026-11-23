"""Form 1, crest line. Method sketched: (a) the author's sine along a bearing, each half-wave its own height, Seed-drawn (Q3), with the sideways
bumps cut to a size whose turn stays under C3's (the 30 m bumps were set through a tracer that hid them, and they make the kink);
(b) the crest's height above the floor eases to a minimum relief instead of falling to the floor, so the ridge carries on at its low end."""
from dataclasses import replace

import numpy as np

from .. import generator as g
from .common import MOVED, PRESET, kink, sheet, step5
from .. import steps as s

MIN_RELIEF_M = 220.0    # [C3, rough] C3's south 500 m: crest about 560 m over a floor about 310-340 m
EASE_M = 80.0           # [PH] softness of the ease


def zones_eased(r, v, _z=g.zones):
    """generator.zones with the crest's relief over the floor eased to MIN_RELIEF_M (softplus): heights, cliff and widths follow."""
    fall = (r.crest_m + r.crest_fall_m_per_km * np.asarray(v, float) / 1000) - (r.floor_m + r.floor_fall_m_per_km * np.asarray(v, float) / 1000)
    eased = MIN_RELIEF_M + EASE_M * np.logaddexp(0, (fall - MIN_RELIEF_M) / EASE_M)
    rr = replace(r, crest_fall_m_per_km=0.0, floor_fall_m_per_km=0.0)        # zones is linear in v; rebuild crest from the eased relief
    out = _z(replace(r), v)
    # scale the profile numbers by eased / linear relief, as zones derives cliff, widths from relief
    k = eased / np.maximum(fall, 1.0)
    floor = out["floor"]
    out["cliff"] = out["cliff"] * k
    out["wc"], out["wa"] = out["wc"] * k, out["wa"] * k
    out["crest"] = floor + (out["crest"] - floor) * k
    return out


BUMP = 10.0             # [PH] sideways bump std; see sweep in __main__
PRE = replace(PRESET, crest_bump_m=BUMP)
MOV = replace(MOVED, crest_bump_m=BUMP)

if __name__ == "__main__":
    for b in (30.0, 20.0, 10.0, 5.0):
        print("bump", b, "kink preset", kink(step5(replace(PRESET, crest_bump_m=b), zones=zones_eased)),
              "seeded", kink(step5(replace(PRESET, swing_tips=(), crest_bump_m=b), zones=zones_eased)))
    z3, zn, zp, zm = sheet("s1_crest", (400, 2600, 0, 4000), {"crest", "steep"},
                           "Form 1 crest: sine swings + 10 m bumps, relief eased to 220 m at the low end", {"zones": zones_eased}, preset=PRE, moved=MOV)
    print("C3", kink(z3), "now", kink(zn), "sketch", kink(zp), "moved", kink(zm))
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp)):
        h = s.crest_height(z, s.crest(z))
        print(lab, "crest height S 0-500 m:", int(np.median(h[-25:])), " N 3-3.5 km:", int(np.median(h[25:50])))
