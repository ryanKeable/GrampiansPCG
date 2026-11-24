"""Round 5 measures: slope shares vs C3 at 10 m, thalweg clamp run, closed hollows near gorges (macro), shoulder roughness, contour pair."""
import sys
from dataclasses import replace
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

TOOLS = Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools")
sys.path.insert(0, str(TOOLS))
from relief import macro as M, generator as G  # noqa: E402
from gen import common as cm  # noqa: E402
import matplotlib; matplotlib.use("Agg")  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(sys.argv[1])


def _fill(z):
    f = np.full_like(z, z.max()); f[0], f[-1], f[:, 0], f[:, -1] = z[0], z[-1], z[:, 0], z[:, -1]
    while True:
        g = np.maximum(z, ndimage.grey_erosion(f, size=3))
        if np.array_equal(g, f):
            return f
        f = g


def slope(z, cell):
    gy, gx = np.gradient(z, cell)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


def to10(z4):
    return ndimage.zoom(z4, 401 / z4.shape[0], order=1)


c3 = cm.load_windows(("C3",))["C3"]
s3 = slope(c3, 10.0)
print(f"C3      >40 {np.mean(s3 > 40):.4f}  18-40 {np.mean((s3 > 18) & (s3 <= 40)):.3f}")
fields = {}
for s in G.SEEDS:
    r = replace(M.GrampiansRecipe(), seed=s)
    z = np.asarray(Image.open(TOOLS / "data/relief_out/grampians" / f"seed_{s}" / "heightfield_16bit.png"), float) / 65535 * G.HMAX_M
    fields[s] = z
    sl = slope(to10(z), 10.0)
    # thalweg clamp run (rows within 2 m of the cap), at 10 m
    r10 = replace(r, cell_m=10.0)
    S = M._structure(r10)
    m, n = M._margin(r10), M.nodes(r10)
    xt = (S["x"] - S["dx"])[m:m + n, 0]
    run = np.max(np.diff(np.flatnonzero(np.r_[True, xt < r.size_m - M.THALWEG_EDGE_M - 2, True])) - 1) * 10.0
    # closed hollows > 2 m on the macro, before vs after fill: count all and those within 150 m of a gorge (gorge mask recomputed)
    zm = M.macro(r10)
    dep = _fill(zm) - zm
    lab, nl = ndimage.label(dep > 0.05)
    mx = ndimage.maximum(dep, lab, range(1, nl + 1)) if nl else np.array([])
    # shoulder roughness: std of 4 m high-pass in the 10-90 m band vs 150-300 m off thalweg
    S4 = M._structure(r)
    m4, n4 = M._margin(r), M.nodes(r)
    d = np.abs(S4["dx"][m4:m4 + n4, m4:m4 + n4])
    hp = z - ndimage.gaussian_filter(z, 25 / 4)
    print(f"seed {s} >40 {np.mean(sl > 40):.4f}  18-40 {np.mean((sl > 18) & (sl <= 40)):.3f}  clamp run {run:.0f} m  "
          f"macro hollows>2m {int(np.sum(mx > 2))} (max {mx.max() if mx.size else 0:.1f})  "
          f"shoulder hp std {hp[(d > 10) & (d < 90)].std():.2f} vs off {hp[(d > 150) & (d < 300)].std():.2f}")

# whole-Patch contour pair, C3 vs every Seed, 25 m contours on a shared colour stretch
fig, ax = plt.subplots(1, 5, figsize=(25, 5.4))
for a, (name, z, cell) in zip(ax, [("C3", c3, 10.0)] + [(f"Seed {s}", np.flipud(f), 4.0) for s, f in fields.items()]):
    ls = matplotlib.colors.LightSource(315, 45)
    a.imshow(ls.hillshade(z, vert_exag=2, dx=cell, dy=cell), cmap="gray", extent=(0, 4, 0, 4))
    a.contour(np.flipud(z), levels=np.arange(250, 900, 25), colors="orange", linewidths=0.35, extent=(0, 4, 0, 4))
    a.set_title(name); a.set_xticks([]); a.set_yticks([])
fig.tight_layout(); fig.savefig(OUT / "round5_contours.png", dpi=80)
# close-up: middle 1.5 km of the scarp and ravine, Seed 42 vs C3
fig, ax = plt.subplots(1, 2, figsize=(12, 6))
for a, (name, z, cell) in zip(ax, [("C3 centre 1.6 km", c3[120:280, 120:280], 10.0), ("Seed 42 centre 1.6 km", np.flipud(fields[42])[300:700, 300:700], 4.0)]):
    a.imshow(matplotlib.colors.LightSource(315, 45).hillshade(z, vert_exag=1.5, dx=cell, dy=cell), cmap="gray")
    a.set_title(name); a.set_xticks([]); a.set_yticks([])
fig.tight_layout(); fig.savefig(OUT / "round5_closeup.png", dpi=80)
