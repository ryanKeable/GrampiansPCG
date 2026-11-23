"""Form 9, dip-slope valleys. Today: weak zones = thin lines of ridged noise, so valleys are narrow grooves at an even spacing.
Common route for merging (research gaps Q3): draw the channel tree first (Genevaux 2013), then cut height around it; noise alone does not merge.
Sketch: channels start on the crest about 500 m apart (jittered), run down the dip at right angles to the crest, snake, and every other pair
merges 500-1100 m west. A broad, round hollow is cut around each (width grows west, deeper after a merge). All in the crest's frame
(a = m across the crest, s = m along it), so it follows a moved or turned ridge. Stream (seed, 17). Chained on forms 1, 3, 4."""
import numpy as np

from .. import generator as g
from .. import noise
from .common import sheet
from .s3_cliff import MOV2, PRE2, zones_cap
from . import s4_tors
from .s4_tors import zone_detail_domes

s4_tors.TOR_REL_LO, s4_tors.TOR_REL_HI, s4_tors.TOR_DEPTH = 250.0, 350.0, 0.5   # tors as kept (round 3)

SPACING_M = 500.0       # [C3] valley heads about 500 m apart at the crest
SNAKE_M = 110.0         # [PH] sideways snake of a channel
MERGE_A = (-1100.0, -500.0)   # [C3, rough] C3's valleys merge 0.5-1.1 km west (spacing 560 m near the crest, 830 m at 700 m west)
MERGE_LEN_M = 350.0     # [PH] length over which a channel bends into its neighbour
W_CREST, W_WEST = 170.0, 320.0   # [PH] hollow half-width at the crest and 1.2 km west ("broad hollows")
DEEP_AFTER_MERGE = 1.5  # [PH]


def channels(r, a, n=24):
    """s (m along the crest) of each channel at each a; (n, *a.shape). Pairs merge: channel 2k+1 bends into 2k with probability 0.7."""
    rng = np.random.default_rng((r.seed, 17))
    s0 = (np.arange(n) - n / 2) * SPACING_M + rng.uniform(-0.25, 0.25, n) * SPACING_M
    sk = np.stack([s0[k] + SNAKE_M * noise.smooth1d(rng, a, 600.0) / 0.26 * 0.5 for k in range(n)])
    merged = np.zeros(n, bool)
    for k in range(1, n, 2):
        if rng.uniform() < 0.7:
            am = rng.uniform(*MERGE_A)
            t = np.clip((am - a) / MERGE_LEN_M, 0, 1)
            t = t * t * (3 - 2 * t)
            sk[k] = sk[k] + (sk[k - 1] - sk[k]) * t
            merged[k - 1] = True
    return sk, merged


def joints_tree(r, x, y, Z):
    a = x - Z["cl"]
    th = np.arctan(np.gradient(Z["cl"][:, 0], g.CELL))[:, None]
    s = (y[:, :1] - 2000.0) + a * np.sin(th) * np.cos(th)
    aw = np.minimum(a, 0.0)
    sk, merged = channels(r, aw)
    d = np.min(np.abs(s[None] - sk), axis=0)
    width = W_CREST + (W_WEST - W_CREST) * np.clip(-aw / r.joint_west_m, 0, 1)
    near = np.argmin(np.abs(s[None] - sk), axis=0)
    depth = np.where(merged[near] & (aw < np.mean(MERGE_A)), DEEP_AFTER_MERGE, 1.0)
    env = np.clip(np.where(a < 0, 1 + a / r.joint_west_m, 1 - a / r.joint_east_m), 0, 1)
    return np.clip(1 - (d / width) ** 2, 0, 1) * env * depth


if __name__ == "__main__":
    fns = {"zones": zones_cap, "zone_detail": zone_detail_domes, "joints": joints_tree}
    sheet("s9_dip", (0, 1800, 0, 4000), {"chan", "crest"},
          "Form 9 dip valleys: channel tree drawn first, broad hollows cut round it (channels cyan)", fns, preset=PRE2, moved=MOV2)


def round2():
    from dataclasses import replace
    fns = {"zones": zones_cap, "zone_detail": zone_detail_domes, "joints": joints_tree}
    sheet("s9_dip_r2", (0, 1800, 0, 4000), {"crest"},
          "Form 9 dip valleys, round 2: channel tree, hollows 60 m deep at the crest (hillshade only)", fns,
          preset=replace(PRE2, joint_low_m=60.0), moved=replace(MOV2, joint_low_m=60.0))


def round3():
    """Other route (research gaps Q3, 'cheap flow run'): the existing stream-power step (erosion.run, steps='stream', unchanged) on the
    sketch's step-5 field, so water merges valleys itself. Started from the tree's hollows so heads stay about 500 m apart."""
    import time
    from dataclasses import replace
    from .. import erosion as e
    from .. import steps as s
    from .common import patched, step5
    import matplotlib.pyplot as plt
    from .. import forms as f
    fns = {"zones": zones_cap, "zone_detail": zone_detail_domes, "joints": joints_tree}
    out = []
    for r in (replace(PRE2, joint_low_m=60.0), replace(MOV2, joint_low_m=60.0)):
        with patched(**fns):
            t = time.time()
            z, info = e.run(r, steps="stream")
            print("stream run", round(time.time() - t, 1), "s", info)
        out.append(s.north_up(r, z))
    z3, zn = s.c3(), step5(PRE2.__class__())
    fig, axs = plt.subplots(1, 4, figsize=(9.6, 3.2), dpi=100)
    box = (0, 1800, 0, 4000)
    for ax, z, b, t in zip(axs, (z3, zn, out[0], out[1]), (box, box, box, (0, 4000, 0, 4000)),
                           ("C3", "Seed 42 now", "Sketch, C3 preset", "Sketch, moved (30 deg)")):
        f.panel(ax, z, f.marks(z), b, {"crest", "chan"}, t)
    fig.suptitle("Form 9 dip valleys, round 3: tree hollows, then the existing stream-power run (channels cyan)", fontsize=7, y=0.995)
    fig.subplots_adjust(0.005, 0.005, 0.995, 0.9, 0.03)
    fig.savefig(f"{__import__('relief.sketches.common', fromlist=['OUT']).OUT}/s9_dip_r3.jpg", pil_kwargs={"quality": 70})
