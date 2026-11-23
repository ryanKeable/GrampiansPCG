"""Pictures for one tuning variant: real C3 vs sim hillshade (same light, exaggeration, scale), height and slope histograms.
Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/plot.py <variant_dir> [<variant_dir> ...]
Reads only the tuning window (bounds from tuning.json). Heights shown relative to each field's own minimum.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from matplotlib.colors import LightSource
from rasterio.windows import from_bounds

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Tools"))
from dem_stats import horn_slope_percent  # noqa: E402

T = json.loads((ROOT / "Tools" / "data" / "tuning.json").read_text("utf-8"))


def real_window():
    with rasterio.open(ROOT / "Tools" / "data" / "grampians_clip_dem10m.tif") as s:
        w = from_bounds(*T["window"]["bounds_xmin_ymin_xmax_ymax"], transform=s.transform).round_offsets().round_lengths()
        z = s.read(1, window=w).astype("float64")
    z = z.reshape(200, 2, 200, 2).mean(axis=(1, 3))  # 20 m, like the sim and tuning.json
    assert abs(np.median(z) - T["stats"]["height_m"]["p50"]) < 0.5, np.median(z)
    return z


def plot_process(d, zr=None):
    """process.png in variant dir d: 8 panels, setup rock and surface -> loop snapshots -> final next to real C3. Needs d/process.npz."""
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch
    p = np.load(d / "process.npz")
    with rasterio.open(d / "heightfield.tif") as s:
        final = s.read(1).astype("float64")
    if zr is None:
        zr = real_window()
    cols = ["#b5543c", "#e8d9a0", "#7a5a96"]  # hard, soft, granite
    cmap = ListedColormap(cols)
    ls = LightSource(315, 45)
    fig, ax = plt.subplots(2, 4, figsize=(16, 8.4))
    ax = ax.ravel()
    step = float(p["xsec_depth_step_m"])
    ax[0].imshow(p["xsec"], cmap=cmap, vmin=1, vmax=3, interpolation="nearest", aspect="auto",
                 extent=[0, 4000, p["xsec"].shape[0] * step, 0])
    ax[0].set_title("1. Rock layers in a slice through the middle,\nbefore any erosion (down to 1 km)", fontsize=9)
    ax[0].set_xlabel("west  <-  distance (m)  ->  east", fontsize=8)
    ax[0].set_ylabel("depth below the start surface (m)", fontsize=8)
    ax[0].legend(handles=[Patch(color=c, label=n) for c, n in zip(cols, ("hard rock", "soft rock", "granite"))],
                 loc="lower left", fontsize=7, framealpha=0.9)
    ax[1].imshow(p["rock_start"], cmap=cmap, vmin=1, vmax=3, interpolation="nearest")
    ax[1].set_title("2. Which rock is at the surface at the start\n(north up, same colours)", fontsize=9)
    panels = [(p["start"], "3. Start surface (before the loop)"), (p["snap_25"], "4. Loop 25% done"),
              (p["snap_50"], "5. Loop 50% done"), (p["snap_75"], "6. Loop 75% done"),
              (final, "7. Final (the sim result)"), (zr, "8. Real Grampians window C3")]
    for a, (z, t) in zip(ax[2:], panels):
        z = np.asarray(z, dtype="float64")
        a.imshow(ls.hillshade(z - z.min(), vert_exag=2, dx=10, dy=10), cmap="gray")  # same call as compare.png
        a.set_title(f"{t}\nhighest minus lowest: {z.max() - z.min():.0f} m", fontsize=9)
    for a in ax[1:]:
        a.axis("off")
    fig.suptitle(f"{d.parent.name}/{d.name}: what the setup built, then how drainage and erosion changed it. "
                 "Hillshades: light from NW, 4 x 4 km. A hillshade hides height, so read the relief in each title.", fontsize=9)
    fig.tight_layout()
    fig.savefig(d / "process.png", dpi=100)
    plt.close(fig)
    print("wrote", d / "process.png")


def main(dirs):
    zr = real_window()
    zr -= zr.min()
    top = max(zr.max(), 1)
    ls = LightSource(315, 45)
    for d in map(Path, dirs):
        import rasterio as rio
        with rio.open(d / "heightfield.tif") as s:
            zs = s.read(1).astype("float64")
        zs -= zs.min()
        fig, ax = plt.subplots(2, 2, figsize=(11, 10))
        for a, z, t in ((ax[0, 0], zr, "real C3"), (ax[0, 1], zs, f"sim {d.parent.name}/{d.name}")):
            a.imshow(ls.hillshade(z, vert_exag=2, dx=10, dy=10), cmap="gray")
            a.set_title(f"{t}  (relief {z.max():.0f} m, 4 x 4 km, light NW, vert x2)")
            a.axis("off")
        hi = max(zr.max(), zs.max())
        ax[1, 0].hist([zr.ravel(), zs.ravel()], bins=np.linspace(0, hi, 40), density=True, label=["real C3", "sim"])
        ax[1, 0].set_title("height above own minimum (m), area share")
        ax[1, 0].legend()
        sr, ss = horn_slope_percent(zr, 10), horn_slope_percent(zs, 10)
        deg = lambda p: np.degrees(np.arctan(p / 100))
        ax[1, 1].hist([deg(sr).ravel(), deg(ss).ravel()], bins=np.linspace(0, 70, 36), density=True, label=["real C3", "sim"])
        ax[1, 1].set_title("slope (degrees), area share")
        ax[1, 1].legend()
        fig.tight_layout()
        fig.savefig(d / "compare.png", dpi=70)
        plt.close(fig)
        print("wrote", d / "compare.png")
        if (d / "process.npz").exists():
            plot_process(d, zr)


if __name__ == "__main__":
    main(sys.argv[1:])
