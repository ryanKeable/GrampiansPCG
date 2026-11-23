"""Form 11, east upland and remnant hill. Today: the upland edge is a line in Patch coordinates (3500 m E at the south edge, 18 deg) and the
hill is placed off it; on Seed 42 only a corner shows and the hill lands outside. Common route (research gaps Q5: Houdini masking, Gaea
Voronoi stretch): a mask, stretched ridged noise inside it, a lone blob for the hill. Sketch: the edge is placed in the ridge's frame, a
Seed-drawn floor width east of the apron toe, widening toward the ridge's low end (C3: floor 776 m N, 1027 m S); valleys on a grain set
relative to the crest (C3's 150 deg grain is about 142 deg off its crest bearing); the hill sits in the floor 300-900 m short of the edge,
drawn only where it lands inside the Patch. Chained on forms 1, 3, 4, 10."""
from dataclasses import replace

import numpy as np

from .. import generator as g
from .. import noise
from .common import sheet
from .s3_cliff import MOV2, PRE2, zones_cap
from .s10_spur import zone_detail_spur

FLOOR_W = (800.0, 1100.0)    # [C3, rough] Seed draws the floor width at the ridge's middle from this range
WIDEN_M_PER_KM = 70.0        # [C3, rough] floor widens toward the low end (C3 about 250 m over its 4 km... rounded up)
GRAIN_OFF_DEG = 142.0        # [C3] upland valley grain relative to the crest bearing
_orig_zones = zones_cap


def upland_edge_frame(r, v):
    v = np.asarray(v, float)
    Z = _orig_zones(r, v)
    toe = Z["cl"] + Z["wc"] + Z["wa"] - Z["bay"]
    rng = np.random.default_rng((r.seed, 18))
    fw = rng.uniform(*FLOOR_W)
    return toe + fw - WIDEN_M_PER_KM * v / 1000 + 120.0 * noise.smooth1d(rng, v, 1500.0)


def hill_place_frame(r):
    rng = np.random.default_rng((r.seed, 19))
    for _ in range(50):                                  # redraw until the hill lands inside the Patch (Q6: placed so it is seen)
        v, off = rng.uniform(-1500.0, 1500.0), rng.uniform(300.0, 900.0)
        x = float(upland_edge_frame(r, v)) - off
        if 400.0 < x < 3600.0:
            return x, v + 2000.0
    return x, v + 2000.0


def zone_detail_upland(r, x, y, Z, z):
    rr = replace(r, up_grain_deg=r.crest_bearing_deg + GRAIN_OFF_DEG, up_relief_share=0.9, east_up_m=60.0)
    return zone_detail_spur(rr, x, y, Z, z)


if __name__ == "__main__":
    fns = {"zones": zones_cap, "zone_detail": zone_detail_upland, "upland_edge": upland_edge_frame, "hill_place": hill_place_frame}
    sheet("s11_upland", (2000, 4000, 0, 4000), {"crest"},
          "Form 11 east upland: edge set a Seed-drawn floor width past the apron toe, grain set off the crest, hill in the floor",
          fns, preset=PRE2, moved=MOV2)
