"""Contact sheets: cross-section + mid-depth map per case. Run: python -m forces.plot (from Tools/)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Patch

from .model import CENTRE, PACKAGES, TOTAL, Dials, fault_trace, lookup

OUT = Path(__file__).resolve().parents[1] / "data" / "forces_out"
COL = [to_rgb(c) for c in ("#4c78a8", "#e45756", "#f2cf5b")]  # Red Man Bluff, Silverband, Mount Difficult
Y0, Y1 = CENTRE[1] - 2000, CENTRE[1] + 2000  # 4 km window centred on the stack
EXT = [0, 4000, Y0, Y1]


def section_image(d):
    x = np.linspace(0, 4000, 400)
    y = np.linspace(Y0, Y1, 400)
    X, Y = np.meshgrid(x, y)
    pkg, h = lookup(d, X, Y)
    img = np.ones(X.shape + (3,))
    for i, c in enumerate(COL):
        img[pkg == i] = np.array(c)
    band = (np.floor(h / 250) % 2 == 1) & (pkg >= 0)  # 250 m bands show repeated slices
    img[band] = img[band] * 0.85
    return img


def draw_case(ax_s, ax_m, d):
    ax_s.imshow(section_image(d), origin="lower", extent=EXT, aspect="equal")
    for i in range(d.n_thrusts):
        fx, fy = fault_trace(d, i)
        ax_s.plot(fx, fy, "k-", lw=1)
    ax_s.axhline(CENTRE[1], color="k", ls=":", lw=0.6)
    ax_s.set_xlim(0, 4000); ax_s.set_ylim(Y0, Y1)
    ax_s.set_title(f"dip {d.dip_deg:g} deg, {d.n_thrusts} thrust(s), fold {'on' if d.fold_on else 'off'}", fontsize=6, loc="left")
    ax_s.set_xlabel("east (m)", fontsize=5, labelpad=1); ax_s.set_ylabel("height (m)", fontsize=5, labelpad=1)
    ax_s.tick_params(labelsize=5)
    x = np.linspace(0, 4000, 200)
    pkg, _ = lookup(d, x, np.full_like(x, CENTRE[1]))
    row = np.ones((1, 200, 3))
    for i, c in enumerate(COL):
        row[0, pkg == i] = np.array(c)
    ax_m.imshow(np.repeat(row, 200, axis=0), extent=[0, 4000, 0, 4000], origin="lower", aspect="equal")
    ax_m.set_title("map at mid-depth cut", fontsize=6, loc="left")
    ax_m.set_xlabel("east (m)", fontsize=5, labelpad=1); ax_m.set_ylabel("north (m)", fontsize=5, labelpad=1)
    ax_m.tick_params(labelsize=5)
    ax_m.annotate("N", (3700, 3000), (3700, 1900), arrowprops=dict(arrowstyle="->", lw=0.6), fontsize=6, ha="center")


def sheet(name, dials, subtitle):
    fig = plt.figure(figsize=(4.8, 2.35 * len(dials) + 2.2))
    gs = fig.add_gridspec(len(dials) + 1, 2, width_ratios=[1.45, 1], height_ratios=[1] * len(dials) + [0.9], hspace=0.5, wspace=0.3,
                          left=0.1, right=0.97, top=1 - 0.5 / (2.35 * len(dials) + 2.2), bottom=0.01)
    fig.text(0.02, 0.992, subtitle, fontsize=6, va="top", weight="bold")
    for r, d in enumerate(dials):
        draw_case(fig.add_subplot(gs[r, 0]), fig.add_subplot(gs[r, 1]), d)
    ax = fig.add_subplot(gs[-1, :]); ax.axis("off")
    ax.legend(handles=[Patch(color=c, label=f"{p[0]} ({p[2]}, {p[1]:g} m)") for c, p in zip(COL, PACKAGES)], loc="upper left",
              fontsize=5, frameon=False, ncol=1, bbox_to_anchor=(0, 1.0))
    fig.text(0.02, 0.005, "Thickness: midpoints of cited ranges, Cameron 2013 Table 3.1 after Cayley and Taylor 1997. \n"
            "Thrust level depths, ramp rise and ramp foot x are placeholder.\n"
            "Placeholders (no source): slip 1.5 km, ramp 30 deg (unverified),\n"
            "fold wavelength 2 km, amplitude 200 m (when on), section 4x4 km,\n"
            "bearing east-west, cut at mid-depth. Black lines: thrusts.\n"
            "Dark bands: 250 m of stack depth. Dotted line: the cut.",
            fontsize=4.3, va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=250)
    fig.savefig(OUT / f"{name}_480.jpg", dpi=100, pil_kwargs={"quality": 50, "optimize": True})
    plt.close(fig)


if __name__ == "__main__":
    for dip in (10, 25, 40):
        sheet(f"forces_dip{dip}", [Dials(dip_deg=dip, n_thrusts=n) for n in range(4)], f"West dip {dip} deg, thrust count 0-3, fold off (placeholders marked)")
    sheet("forces_fold_dip25", [Dials(dip_deg=25, n_thrusts=3, fold_on=True)], "Fold-on example: dip 25 deg, 3 thrusts (placeholders marked)")
