"""Form 10, second spur line. Today: a 40 m Gaussian bump 550 m west of the crest, parallel to it, on the dip slope: lost in the slope and noise.
Common route (research gaps Q4: Unreal landscape splines, World Machine layout shapes, Houdini mask by distance): a second curve, distance to it,
a height profile. Sketch: the spur is its own curve leaving the crest's high end at an angle (C3's runs NNW, about 15 deg off the crest) so it
diverges; a lesser ridge profile on it AND a strike hollow between it and the crest, which is what makes it read. Seed-drawn: which end (the high
one by default), angle, length. Crest frame only. Chained on forms 1, 3, 4 (today's dip joints, form 9 is open)."""
from dataclasses import replace

import numpy as np

from .. import generator as g
from .common import sheet
from .s3_cliff import MOV2, PRE2, zones_cap
from . import s4_tors
from .s4_tors import zone_detail_domes

s4_tors.TOR_REL_LO, s4_tors.TOR_REL_HI, s4_tors.TOR_DEPTH = 250.0, 350.0, 0.5
SPUR_ANGLE_DEG = 15.0   # [C3, rough] spur runs NNW while the crest runs NNE-ish
SPUR_START_M = 300.0    # [PH] leaves the crest this far west at its start
SPUR_LEN_M = 2200.0     # [C3, rough] C3's spur line about 2.2-3.8 km N, plus beyond the edge
SPUR_H_M, SPUR_W_M = 50.0, 160.0      # [PH] spur height over the dip surface, half-width
HOLLOW_M, HOLLOW_W_M = 35.0, 140.0    # [PH] strike hollow between spur and crest


def zone_detail_spur(r, x, y, Z, z):
    z = zone_detail_domes(replace(r, spur_m=0.0), x, y, Z, z)
    a = x - Z["cl"]                                   # m east of the crest (west negative)
    v = y[:, :1] - 2000.0
    v0 = 2000.0 - SPUR_LEN_M                          # high end: the north end for a south-falling crest (crest_fall > 0)
    t = np.clip((v - v0) / SPUR_LEN_M, 0, 1)          # 0 at the spur's start, 1 at its end
    off = -(SPUR_START_M + (v - v0).clip(0) * np.tan(np.radians(SPUR_ANGLE_DEG)))
    on = (v > v0) * np.clip(t * 4, 0, 1)              # fades in over its first quarter
    d = a - off
    ridge = SPUR_H_M * np.exp(-(d / SPUR_W_M) ** 2)
    hollow = HOLLOW_M * np.exp(-((a - off / 2) / HOLLOW_W_M) ** 2) * (np.abs(off) > 2 * HOLLOW_W_M)
    return z + (ridge - hollow) * on


if __name__ == "__main__":
    sheet("s10_spur", (0, 2400, 1600, 4000), {"crest", "spur"},
          "Form 10 spur: its own line leaving the crest's high end 15 deg off, with a hollow between (dotted: C3's spur at 800 E)",
          {"zones": zones_cap, "zone_detail": zone_detail_spur}, preset=PRE2, moved=MOV2)


def round2():
    global SPUR_H_M, HOLLOW_M, HOLLOW_W_M, SPUR_START_M
    SPUR_H_M, HOLLOW_M, HOLLOW_W_M, SPUR_START_M = 70.0, 60.0, 160.0, 400.0
    import matplotlib.pyplot as plt
    from .common import C, OUT, s
    z3, zn, zp, zm = sheet("s10_spur_r2", (0, 2400, 1600, 4000), {"crest", "spur"},
                           "Form 10 spur, round 2: 70 m spur, 60 m hollow between it and the crest (dotted: C3's spur at 800 E)",
                           {"zones": zones_cap, "zone_detail": zone_detail_spur}, preset=PRE2, moved=MOV2)
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 2.0), dpi=100)
    xs = np.arange(s.N) * C
    for ax, yk in zip(axs, (2800, 3400)):
        i = int(np.argmin(np.abs(s.NORTH - yk)))
        for z, lab, c in ((z3, "C3", "k"), (zn, "Seed 42 now", "tab:red"), (zp, "sketch", "tab:blue")):
            ax.plot(xs, z[i], color=c, lw=1, label=lab)
        ax.axvline(800, color="y", ls=":"); ax.set_xlim(0, 2400); ax.set_title(f"E-W section at {yk} m N", fontsize=7)
        ax.tick_params(labelsize=6); ax.legend(fontsize=6)
    fig.tight_layout(); fig.savefig(OUT / "s10_spur_r2_sections.jpg", pil_kwargs={"quality": 75})
