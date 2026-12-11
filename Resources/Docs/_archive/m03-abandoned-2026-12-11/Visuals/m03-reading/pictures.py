"""Reference reading of C3 and its 3x3 ring: plain hillshades (judging) and gridded/contour copies (positions).
Same approach as Visuals/m03-se/neighbours/neighbours.py. Run from Tools/:
.venv/Scripts/python.exe ../Resources/Docs/Visuals/m03-reading/pictures.py"""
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
WIN = json.load(open("data/windows_candidates.json"))["windows"]


def cut(name, ex0, ey0, ex1, ey1):
    """km relative to window `name`'s SW corner -> 10 m heights (row 0 = north)."""
    x0, y0 = WIN[name]["window"]["bounds_xmin_ymin_xmax_ymax"][:2]
    with rasterio.open(DEM) as src:
        return src.read(1, window=from_bounds(x0 + ex0 * 1000, y0 + ey0 * 1000, x0 + ex1 * 1000, y0 + ey1 * 1000, transform=src.transform)).astype(float)


def block(z, k):
    h, w = (z.shape[0] // k) * k, (z.shape[1] // k) * k
    return z[:h, :w].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def shade(z, cell):
    return LightSource(315, 45).hillshade(z, vert_exag=2, dx=cell, dy=cell)


def save(fig, fname):
    fig.savefig(OUT / fname, dpi=110, pil_kwargs={"quality": 88})
    plt.close(fig)


def plain(fname, z, cell, size=10):
    """Judging picture: hillshade only, no axes, no overlays."""
    fig = plt.figure(figsize=(size, size * z.shape[0] / z.shape[1]))
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.imshow(shade(z, cell), cmap="gray")
    save(fig, fname)


def gridded(fname, z, cell, ext, cont, title, unit_km=True, box=None, grid=1.0):
    """Position picture: hillshade + contours + grid, axes in km (or m)."""
    fig, ax = plt.subplots(figsize=(10, 10 * (ext[3] - ext[2]) / (ext[1] - ext[0])))
    ax.imshow(shade(z, cell), cmap="gray", extent=ext)
    ys, xs = np.linspace(ext[3], ext[2], z.shape[0]), np.linspace(ext[0], ext[1], z.shape[1])
    if cont:
        cs = ax.contour(xs, ys, z, np.arange(200, 1300, cont), colors="#b03030", linewidths=0.4)
        ax.clabel(cs, cs.levels[::2], fontsize=6, fmt="%d")
    ax.set_xticks(np.arange(np.ceil(ext[0] / grid) * grid, ext[1] + 1e-6, grid))
    ax.set_yticks(np.arange(np.ceil(ext[2] / grid) * grid, ext[3] + 1e-6, grid))
    ax.grid(color="c", lw=0.5, ls=":")
    if box:
        ax.add_patch(plt.Rectangle(box[:2], box[2], box[3], fill=False, ec="yellow", lw=2))
    ax.set_title(title, fontsize=8)
    fig.tight_layout()
    save(fig, fname)


if __name__ == "__main__":
    ring = cut("C3", -4, -4, 8, 8)
    plain("ring_3x3_plain.jpg", ring[::2, ::2], 20)
    gridded("ring_3x3_grid.jpg", ring[::2, ::2], 20, (-4, 8, -4, 8), 50,
            "C3 3x3 ring: hillshade 315/45 x2, 50 m contours, km from C3 SW corner; yellow = C3", box=(0, 0, 4, 4))
    c3 = cut("C3", 0, 0, 4, 4)
    print("C3", c3.shape, c3.min(), c3.max())
    plain("c3_10m_plain.jpg", c3, 10)
    plain("c3_20m_plain.jpg", block(c3, 2), 20)
    gridded("c3_10m_grid.jpg", c3, 10, (0, 4000, 0, 4000), 25,
            "C3 10 m: 25 m contours, Patch metres (x east, y north), 250 m grid", grid=250)
    for w in ("C2", "C4", "C5", "C6"):
        zw = cut(w, 0, 0, 4, 4)
        gridded(f"{w.lower()}_grid.jpg", zw, 10, (0, 4000, 0, 4000), 50,
                f"{w} 10 m: 50 m contours, metres from {w} SW corner, 500 m grid", grid=500)
        print(w, zw.min(), zw.max())
