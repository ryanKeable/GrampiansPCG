"""Final heightfield files. Heights are metres above the valley floor (base level 0), 20 m spacing, nodes = cells + 1.
GeoTIFF: float32, north-up, no CRS (a local frame, metres), pixel centres at 0, 20, ... 4000 m east and north of the SW corner.
PNG: 16-bit grey, card 11 format (Tools/data/spike_heightfield/heightfield_201.json): value = h / hmax * 65535, row 0 = south (y = 0).
"""
import json
import struct
import zlib
from pathlib import Path

import numpy as np
import rasterio
from rasterio.transform import from_origin

from .model import CELL

HMAX = 1000.0  # m; fixed (not the field's own max) so PNGs from different runs share one scale. Start 600 + roughness + 175 uplift stays below it.


def png16(path, v):
    """v: uint16 array, row 0 first."""
    h, w = v.shape
    rows = b"".join(b"\x00" + struct.pack(f">{w}H", *r) for r in v.tolist())
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 16, 0, 0, 0, 0))
                          + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


def write_outputs(z, folder, stem="heightfield"):
    """z: (nodes, nodes), row 0 = south. Writes <stem>.tif, <stem>.png, <stem>.json."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    n = z.shape[0]
    assert z.max() < HMAX and z.min() >= 0
    tr = from_origin(-CELL / 2, (n - 1) * CELL + CELL / 2, CELL, CELL)
    with rasterio.open(folder / f"{stem}.tif", "w", driver="GTiff", height=n, width=n, count=1, dtype="float32", transform=tr) as dst:
        dst.write(np.flipud(z).astype("float32"), 1)
    png16(folder / f"{stem}.png", np.round(z / HMAX * 65535).astype(np.uint16))
    (folder / f"{stem}.json").write_text(json.dumps({
        "size_m": (n - 1) * CELL, "samples": n, "cell_m": CELL, "hmax_m": HMAX, "png_value": "h/hmax*65535",
        "heights": "metres above the valley floor (base level 0)", "row0": "y=0 (south)",
        "geotiff": "float32, north-up (row 0 = north), no CRS, pixel centres at 0..size_m"}, indent=1))
