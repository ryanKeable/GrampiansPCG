import sys, json; sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import numpy as np
from scipy import ndimage as ndi
from relief import c3_features as F
c3 = ndi.zoom(F.read(F.C3), 0.5, order=1)
g = F.png_field(F.TOOLS / "data/relief_out/generator/seed_42/heightfield.png")
it = F.png_field(F.TOOLS / "data/ridges_out/best/heightfield.png")
out = {}
for k, f in (("C3", c3), ("gen42", g), ("it10", it)):
    filled, acc, rec, b = F.flow(f, 20.0)
    s, asp = F.slope_aspect(ndi.gaussian_filter(f, 2), 20.0)
    rel = (asp - F.STRIKE) % 180; ang = np.minimum(rel, 180 - rel)
    trunk = acc > 3e6
    d = ndi.distance_transform_edt(~trunk) * 20.0 if trunk.any() else np.full(f.shape, 1e9)
    ch = (acc > 2e4) & ~trunk
    bins = [(0, 200), (200, 500), (500, 1000), (1000, 4000)]
    out[k] = {"trunk_cells": int(trunk.sum()),
              "channel_angle_to_strike_by_distance_from_trunk_m": {f"{a}-{bb}": (round(float(np.median(ang[ch & (d >= a) & (d < bb)])), 1) if (ch & (d >= a) & (d < bb)).sum() > 20 else None) for a, bb in bins},
              "trunk_angle_to_strike_med": round(float(np.median(ang[trunk])), 1) if trunk.any() else None,
              "flat_share_slope_lt3": round(float((s < 3).mean()), 3),
              "slope_p50_by_zone_west_mid_east": [round(float(np.median(s[:, a:bb])), 1) for a, bb in ((0, 60), (60, 120), (120, 200))]}
print(json.dumps(out, indent=1))
