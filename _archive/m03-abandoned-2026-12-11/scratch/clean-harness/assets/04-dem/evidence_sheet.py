"""Picture sheet for the author (ticket 04): C3 and C5 side by side at 20 m, plain, highlighted,
and rebuilt from their neighbours. Read-only; uses the DEM and steps4_lines.npz.

Usage: python evidence_sheet.py <dem.tif> <out_dir>   (run steps4.py first)
Highlights: red line = crest; red dots = crest peaks, blue dots = saddles (prominence >= 20 m);
cyan line = valley low line; yellow triangles = dip valleys found 600 m west of the crest
(check c); magenta crosses = steepening points on the dip streams (C3 only, step 4a).
"""
import sys

import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from signatures import blur, bm, running_mean  # noqa: E402
from render_20m import hillshade  # noqa: E402

CELLS = {"C3": (400, 600), "C5": (0, 200)}     # strip rows at 20 m (strip = DEM rows 2800-4400)


def main(dem_path, out):
    dem = np.array(Image.open(dem_path), dtype=np.float64)
    z = bm(dem[2800:4400, 2400:3800])
    d = np.load(f"{out}/steps4_lines.npz")
    cf, low, ch, keep, knicks = d["cf"], d["low"], d["ch"], d["keep"], d["knicks"]
    det_ch = ch - running_mean(ch, 101)
    # dip valleys (check c, 600 m line)
    Z = blur(z, 2.0)
    line = np.array([np.interp(cf[r] - 30, np.arange(z.shape[1]), Z[r]) for r in range(z.shape[0])])
    det = line - running_mean(line, 51)
    mins = []
    for r in range(7, len(det) - 7):
        if det[r] == det[r - 7:r + 8].min():
            if min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10:
                mins.append(r)
    fig, axs = plt.subplots(2, 2, figsize=(12, 12.4))
    for j, (name, (r0, r1)) in enumerate(CELLS.items()):
        g = z[r0:r1, 200:400]
        hs = hillshade(g, 20.0)
        ext = [0, 4000, 0, 4000]
        axs[0, j].imshow(hs, cmap="gray", extent=ext, vmin=0, vmax=1)
        axs[0, j].set_title(f"{name}, 20 m block mean (plain)")
        ax = axs[1, j]
        ax.imshow(hs, cmap="gray", extent=ext, vmin=0, vmax=1)
        rows = np.arange(r0, r1)
        y = 4000 - (rows - r0) * 20 - 10
        ax.plot((cf[rows] - 200) * 20 + 10, y, "r-", lw=1.5, label="crest")
        lv = (low[rows] - 200) * 20 + 10
        ok = lv <= 4000
        ax.plot(lv[ok], y[ok], "c-", lw=1.5, label="valley low line")
        for r in keep:
            if r0 <= r < r1:
                ax.plot((cf[r] - 200) * 20 + 10, 4000 - (r - r0) * 20 - 10,
                        "o", color="red" if det_ch[r] > 0 else "blue", ms=6)
        for r in mins:
            if r0 <= r < r1:
                ax.plot((cf[r] - 30 - 200) * 20 + 10, 4000 - (r - r0) * 20 - 10, "v", color="yellow",
                        ms=9, mec="k")
        if name == "C3":
            for kr, kc in knicks:
                if 200 <= kr < 400:
                    ax.plot((kc - 200) * 20 + 10, 4000 - (kr - 200) * 20 - 10, "x", color="magenta", ms=8, mew=2)
        ax.set_xlim(0, 4000); ax.set_ylim(0, 4000)
        ax.set_title(f"{name}, highlighted")
        ax.legend(loc="lower right", fontsize=8)
    for ax in axs.ravel():
        ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
    fig.suptitle("C3 and C5 at 20 m. Red: crest, its peaks (red) and saddles (blue). Cyan: valley low line.\n"
                 "Yellow: dip valleys found 600 m west of the crest. Magenta: steepening points on C3's dip streams.",
                 fontsize=10)
    fig.tight_layout(); fig.savefig(f"{out}/04_evidence_c3_c5.png", dpi=90); plt.close(fig)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
