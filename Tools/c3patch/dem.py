"""The DEM reader and picture helpers, copied unchanged from Tools/m03n/common.py.

Copied, not imported: the lint rules ban sys.path edits, and M03N is closed.

Data: Vicmap Elevation 10 m DEM, CC BY 4.0 (Resources/Docs/Plan.md).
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
CELL_M = 10.0  # DEM spacing, metres


def load_dem() -> Arr:
    with rasterio.open(DEM) as d:
        z = d.read(1).astype(np.float64)
        nodata = d.nodata
    if nodata is not None:
        z[z <= -1e30] = np.nan
    return np.asarray(z, dtype=np.float64)


def hillshade(z: Arr, cell: float = CELL_M, az: float = 315.0, alt: float = 45.0) -> Arr:
    gy, gx = np.gradient(z, cell)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.asarray(np.clip(hs, 0, 1), dtype=np.float64)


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
