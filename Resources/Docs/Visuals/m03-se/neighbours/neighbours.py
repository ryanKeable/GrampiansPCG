"""C3 and its neighbouring 4 km cells, plain hillshade (2026-11-30, author: "visually inspect the neighbouring cells").
Run from Tools/: .venv/Scripts/python.exe ../Resources/Docs/Visuals/m03-se/neighbours/neighbours.py"""
import json
from pathlib import Path
import numpy as np
import rasterio
from rasterio.windows import from_bounds
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource

OUT = Path(__file__).parent
DEM = "data/vmelev_dem10m_Geotiff_GDA94_VicGrid/vmelev_dem10m_Geotiff_GDA94_Vicgrid.tif"
x0, y0, x1, y1 = json.load(open("data/windows_candidates.json"))["windows"]["C3"]["window"]["bounds_xmin_ymin_xmax_ymax"]


def sheet(name, ex0, ey0, ex1, ey1, step, cont):
    """ex/ey in km relative to C3's SW corner."""
    with rasterio.open(DEM) as src:
        z = src.read(1, window=from_bounds(x0 + ex0 * 1000, y0 + ey0 * 1000, x0 + ex1 * 1000, y0 + ey1 * 1000, transform=src.transform)).astype(float)
    z = z[::step, ::step]
    hs = LightSource(315, 45).hillshade(z, vert_exag=2, dx=10 * step, dy=10 * step)
    fig, ax = plt.subplots(figsize=(10, 10 * (ey1 - ey0) / (ex1 - ex0)))
    ext = (ex0, ex1, ey0, ey1)
    ax.imshow(hs, cmap="gray", extent=ext)
    ys, xs = np.linspace(ey1, ey0, z.shape[0]), np.linspace(ex0, ex1, z.shape[1])
    cs = ax.contour(xs, ys, z, np.arange(200, 1300, cont), colors="#b03030", linewidths=0.4)
    ax.clabel(cs, cs.levels[::2], fontsize=6, fmt="%d")
    for gx in range(int(np.ceil(ex0 / 4)) * 4, int(ex1) + 1, 4):
        ax.axvline(gx, color="c", lw=0.8, ls="--")
    for gy in range(int(np.ceil(ey0 / 4)) * 4, int(ey1) + 1, 4):
        ax.axhline(gy, color="c", lw=0.8, ls="--")
    ax.add_patch(plt.Rectangle((0, 0), 4, 4, fill=False, ec="yellow", lw=2))
    ax.add_patch(plt.Rectangle((2.5, 0), 1.5, 2.5, fill=False, ec="orange", lw=1.5))
    ax.set_title(f"{name}: plain hillshade (315/45, x2), {cont} m contours; yellow = C3, orange = SE box, cyan = 4 km cells; km from C3 SW corner", fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.jpg", dpi=110, pil_kwargs={"quality": 85})
    print(name, z.shape, f"{z.min():.0f}-{z.max():.0f} m")


sheet("ring_3x3", -4, -4, 8, 8, 2, 50)       # C3 and its 8 neighbours
sheet("se_east_south", 0, -4, 12, 6, 1, 25)  # C3's SE, the cells east and south, and the range beyond


def annotated():
    """Builder's by-eye reading of se_east_south (2026-11-30), labels in km from C3's SW corner. Positions approximate."""
    with rasterio.open(DEM) as src:
        z = src.read(1, window=from_bounds(x0, y0 - 4000, x0 + 12000, y0 + 6000, transform=src.transform)).astype(float)
    hs = LightSource(315, 45).hillshade(z, vert_exag=2, dx=10, dy=10)
    fig, ax = plt.subplots(figsize=(10, 10 * 10 / 12))
    ax.imshow(hs, cmap="gray", extent=(0, 12, -4, 6))
    ys, xs = np.linspace(6, -4, z.shape[0]), np.linspace(0, 12, z.shape[1])
    ax.contour(xs, ys, z, np.arange(200, 1300, 100), colors="#b03030", linewidths=0.4)
    ax.add_patch(plt.Rectangle((0, 0), 4, 4, fill=False, ec="yellow", lw=2))
    ax.add_patch(plt.Rectangle((2.5, 0), 1.5, 2.5, fill=False, ec="orange", lw=1.5))
    box = dict(boxstyle="round", fc="white", alpha=0.85, lw=0)
    for (x, y), t in {(0.9, 3.0): "1 main ridge\n(the Patch's crest)", (2.0, -1.2): "2 flat valley floor\n(runs NNE, on through\nnorth and south)",
                      (3.65, 2.0): "3 the one\nrounded hill", (7.5, 1.0): "4 eastern range body\n(rises east to ~1100 m)",
                      (5.0, 0.4): "5 its spurs run W/SW\ndown to the floor;\nonly their tips\nreach the Patch", (4.2, -2.8): "6 southern lobe of the\neastern range"}.items():
        ax.annotate(t, (x, y), (x + 0.3, y + 0.5) if x < 4 else (x, y), fontsize=8, bbox=box, arrowprops=dict(arrowstyle="->", color="yellow") if x < 4 else None)
    for (a, b), (c, d) in (((6.2, 1.2), (4.3, 0.5)), ((6.0, 3.0), (4.4, 2.6)), ((5.0, -1.0), (3.9, -0.3))):
        ax.annotate("", (c, d), (a, b), arrowprops=dict(arrowstyle="->", color="orange", lw=1.5))
    ax.set_title("C3 and its east / south neighbours, builder's by-eye reading (unverified positions). Yellow C3, orange SE box; km from C3 SW corner", fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "se_east_south_annotated.jpg", dpi=110, pil_kwargs={"quality": 85})


annotated()
