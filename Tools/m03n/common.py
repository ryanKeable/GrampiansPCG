"""Shared helpers for M03N (terrain by forms): the reference relief and pictures.

Every measure and picture in M03N is a script built on these helpers, so anyone
can re-run it and get the same result.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
import rasterio  # type: ignore[import-not-found]

Arr = npt.NDArray[np.float64]

ROOT = Path(__file__).resolve().parents[2]
DEM = ROOT / "Tools" / "data" / "grampians_clip_dem10m.tif"
OUT = ROOT / "Tools" / "m03n" / "out"
CELL_M = 10.0  # DEM spacing, metres
N = 400  # cells per 4 km side at 10 m

# DEM row/col of each window's north-west corner (rows grow south, cols grow east).
# C3: VicGrid (EPSG:3111) bounds (2277160, 2458130, 2281160, 2462130), from
# .claude/go-ahead/2026-12-11-comparison-step.md; DEM rows 3600-4000, cols 2800-3200.
# C5: "8 km north of it" (GLOSSARY.md), so rows 2800-3200, same cols.
WINDOWS = {"C3": (3600, 2800), "C5": (2800, 2800)}


def load_dem() -> Arr:
    with rasterio.open(DEM) as d:
        z = d.read(1).astype(np.float64)
        nodata = d.nodata
    if nodata is not None:
        z[z <= -1e30] = np.nan
    return np.asarray(z, dtype=np.float64)


def window(z: Arr, name: str, ring: int = 0) -> Arr:
    """A 4x4 km window, optionally with `ring` neighbouring cells on every side."""
    r, c = WINDOWS[name]
    return z[r - ring * N : r + (ring + 1) * N, c - ring * N : c + (ring + 1) * N]


def hillshade(z: Arr, cell: float = CELL_M, az: float = 315.0, alt: float = 45.0) -> Arr:
    gy, gx = np.gradient(z, cell)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.asarray(np.clip(hs, 0, 1), dtype=np.float64)


def slope_deg(z: Arr, cell: float = CELL_M) -> Arr:
    gy, gx = np.gradient(z, cell)
    return np.asarray(np.degrees(np.arctan(np.hypot(gx, gy))), dtype=np.float64)


def shaded_relief(
    ax: Any,
    z: Arr,
    cell: float = CELL_M,
    vmin: float | None = None,
    vmax: float | None = None,
    title: str = "",
) -> None:
    """Hillshade tinted by height, axes in km, north up."""
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]

    h, w = z.shape
    ext = (0, w * cell / 1000, 0, h * cell / 1000)
    norm = plt.Normalize(
        vmin if vmin is not None else np.nanmin(z), vmax if vmax is not None else np.nanmax(z)
    )
    rgb = plt.cm.terrain(norm(z))[..., :3]
    hs = hillshade(z, cell)[..., None]
    ax.imshow(rgb * (0.35 + 0.65 * hs), extent=ext, origin="upper")
    ax.set_title(title, fontsize=9)
    ax.set_xlabel("km east")
    ax.set_ylabel("km north")
