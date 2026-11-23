"""Write one run's files: heightfield.tif, recipe.json, stats.json, run_report.json, hillshade.png.
Stats come from dem_stats.measure, so stats.json has the same shape as Tools/data/window_a_stats.json.
Needs Tools/sim and Tools/ on sys.path (sim.py and the tests put them there).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from matplotlib.colors import LightSource
from rasterio.transform import from_origin

from consts import CELL
from dem_stats import CHANNEL_AREA_M2, RIDGE_WAVELENGTH_RANGE_M, measure, write_json


def write_outputs(out_dir, recipe, z, report, log=print, process=None):
    """Write the five run files into out_dir (plus process.npz when process is a dict of arrays). Returns the stats dict (dem_stats.measure's first output)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    z = np.asarray(z, dtype="float64")
    rows, cols = z.shape
    stats, slope_shape, _ = measure(z, CELL)
    with rasterio.open(out_dir / "heightfield.tif", "w", driver="GTiff", height=rows, width=cols, count=1,
                       dtype="float32", transform=from_origin(0, rows * CELL, CELL, CELL)) as dst:
        dst.write(z.astype("float32"), 1)
    (out_dir / "recipe.json").write_text(json.dumps(recipe, indent=2) + "\n", "utf-8")
    write_json(out_dir / "stats.json", {
        "window": {"name": f"simulated seed {recipe['seed']}", "cell_size_m": CELL,
                   "shape_rows_cols": [rows, cols], "slope_shape_rows_cols": list(slope_shape)},
        "method": {"slope": "Horn 3x3, edge ring dropped", "channel_area_m2": CHANNEL_AREA_M2,
                   "flow": "Landlab D8 + DepressionFinderAndRouter",
                   "ridge_wavelength_range_m": list(RIDGE_WAVELENGTH_RANGE_M),
                   "ridge_method": "plane-removed, Hann-windowed 2D FFT peak"},
        "stats": stats})
    write_json(out_dir / "run_report.json", report)
    plt.imsave(out_dir / "hillshade.png",
               LightSource(315, 45).hillshade(z, vert_exag=2, dx=CELL, dy=CELL), cmap="gray")
    if process is not None:
        np.savez_compressed(out_dir / "process.npz", **process)
    log(f"wrote heightfield.tif, recipe.json, stats.json, run_report.json, hillshade.png to {out_dir}")
    return stats
