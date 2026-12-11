"""Read-only: render C3 and C5 as 20 m block-mean hillshades (ticket 04).

Usage: python render_20m.py <dem.tif> <out_dir>
Cells (DEM rows/cols, 10 m, rows from top): C3 rows 3600-4000 cols 2800-3200;
C5 rows 2800-3200 cols 2800-3200. Light from NW (315 deg), altitude 45 deg.
"""
import sys
import numpy as np
from PIL import Image

CELLS = {"c3": (3600, 2800), "c5": (2800, 2800)}


def load(path):
    return np.array(Image.open(path), dtype=np.float64)


def block_mean(a, k=2):
    h, w = a.shape
    return a[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def hillshade(z, cell, az=315.0, alt=45.0):
    gy, gx = np.gradient(z, cell)          # rows run south, so gy is -dz/dnorth
    dzdx, dzdy = gx, -gy
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdx, -dzdy)      # direction the slope faces, from north
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)


def main(dem, out):
    a = load(dem)
    for name, (r, c) in CELLS.items():
        z = block_mean(a[r:r + 400, c:c + 400], 2)   # 200 x 200 at 20 m
        hs = hillshade(z, 20.0)
        img = Image.fromarray((hs * 255).astype(np.uint8)).resize((1000, 1000), Image.BILINEAR)
        img.save(f"{out}/{name}_20m_hillshade.png")
        print(name, "min %.1f max %.1f" % (z.min(), z.max()))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
