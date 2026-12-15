"""Colour + greyscale contoured relief sheet for a run folder: python -m relief.tests.relief_sheet FOLDER SEED [SEED ...].
First column is C3. Rows: colour (terrain ramp, hillshaded), grey (hillshade only). Shared height range; 25 m contours, 100 m heavier. North up."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource

from relief import measures, visual_audit


def main(folder, seeds):
    folder = Path(folder)
    seeds = ["C3"] + list(seeds)
    grids = [visual_audit.windows20(("C3",))["C3"]] + [measures.seed_grid(folder, s) for s in seeds[1:]]
    z0, z1 = min(float(g.min()) for g in grids), max(float(g.max()) for g in grids)
    lv = np.arange(np.floor(z0 / 25) * 25, z1 + 25, 25)
    ls = LightSource(315, 45)
    fig, ax = plt.subplots(2, len(seeds), figsize=(6.5 * len(seeds), 13), squeeze=False)
    for j, (s, g) in enumerate(zip(seeds, grids)):
        ys, xs = np.linspace(4, 0, g.shape[0]), np.linspace(0, 4, g.shape[1])
        for i, (img, cmap) in enumerate((
                (ls.shade(g, plt.cm.terrain, vmin=z0, vmax=z1, vert_exag=2, dx=20, dy=20), None),
                (ls.hillshade(g, vert_exag=2, dx=20, dy=20), "gray"))):
            a = ax[i, j]
            a.imshow(img, cmap=cmap, extent=(0, 4, 0, 4), vmin=0 if cmap else None, vmax=1 if cmap else None)
            a.contour(xs, ys, g, lv, colors="k" if i == 0 else "#c03030",
                      linewidths=[1.0 if l % 100 == 0 else 0.3 for l in lv])
            a.set_title(f"{s if s == 'C3' else f'seed {s}'} {'colour' if i == 0 else 'grey'}  ({g.min():.0f}-{g.max():.0f} m)", fontsize=10)
            a.set_xlabel("km")
    fig.suptitle(f"{folder.name}: 25 m contours, 100 m heavy, shared range {z0:.0f}-{z1:.0f} m, north up", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out = folder / "relief_sheet.png"
    fig.savefig(out, dpi=100)
    print(out)


def contours_only(folder, seeds, sigma_cells=2):
    """One row: C3 raw, then each Seed Gaussian-smoothed (sigma_cells x 20 m) to drop fine roughness. Same levels as main()."""
    from scipy.ndimage import gaussian_filter
    folder = Path(folder)
    grids = [visual_audit.windows20(("C3",))["C3"]] + [gaussian_filter(measures.seed_grid(folder, s), sigma_cells) for s in seeds]
    names = ["C3"] + [f"seed {s} (smoothed)" for s in seeds]
    z0, z1 = min(float(g.min()) for g in grids), max(float(g.max()) for g in grids)
    lv = np.arange(np.floor(z0 / 25) * 25, z1 + 25, 25)
    fig, ax = plt.subplots(1, len(grids), figsize=(6.5 * len(grids), 7), squeeze=False)
    for a, n, g in zip(ax[0], names, grids):
        ys, xs = np.linspace(4, 0, g.shape[0]), np.linspace(0, 4, g.shape[1])
        a.contour(xs, ys, g, lv, colors="k", linewidths=[1.2 if l % 100 == 0 else 0.4 for l in lv])
        a.set_aspect("equal")
        a.set_title(f"{n}  ({g.min():.0f}-{g.max():.0f} m)", fontsize=11)
        a.set_xlabel("km")
    fig.suptitle(f"{folder.name}: contours only, 25 m / 100 m heavy, Seeds smoothed sigma {sigma_cells * 20} m, north up", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    out = folder / "contours_sheet.png"
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    if sys.argv[1] == "--contours":
        contours_only(sys.argv[2], [int(s) for s in sys.argv[3:]])
    else:
        main(sys.argv[1], [int(s) for s in sys.argv[2:]])
