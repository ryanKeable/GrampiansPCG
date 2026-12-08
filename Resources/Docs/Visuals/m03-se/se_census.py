"""SE box census (copied 2026-11-30 from m03-census-3seed/se for the SE runs): C3 vs Seeds 42/101/202 in 2500-4000 E, 0-2500 N. Analysis only.
Run: Tools/.venv/Scripts/python.exe se_census.py (from anywhere; puts Tools/ on sys.path)."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from matplotlib.patches import Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "Tools"))
from relief import visual_audit as va, measures  # noqa: E402

RUN_NAME = sys.argv[1]  # 2026-11-30 SE runs: python se_census.py RUN_NAME; pictures go to ./RUN_NAME/
OUT = Path(__file__).parent / RUN_NAME
OUT.mkdir(exist_ok=True)
RUN = ROOT / "Tools/data/relief_out" / RUN_NAME
C = 20.0
R0, R1, C0, C1 = 75, 200, 125, 200          # box rows (north-up) and cols
HILL_M, OPEN_M, PROM_M = 15.0, 1000.0, 15.0

grids = {"C3": va.windows20(("C3",))["C3"]}
for s in (42, 101, 202):
    grids[str(s)] = measures.seed_grid(RUN, s)
names = list(grids)


def floor_of(z):
    # morphological opening (min then max) with a 1 km square: keeps ramps and broad floors, removes hills narrower than 1 km
    k = int(OPEN_M / C)
    return ndimage.grey_opening(z, size=(k, k), mode="nearest")


def prominences(z):
    """Union-find prominence on the whole Patch (8-neighbour). Cells are added high to low; when two components meet, the one with the
    lower peak ends at that saddle. A component touching the Patch edge counts as joined to higher ground outside (its peak ends there).
    Returns list of (row, col, peak, prominence)."""
    H, W = z.shape
    zf = z.ravel()
    order = np.argsort(-zf, kind="stable")
    parent = -np.ones(zf.size, int)
    peak = np.arange(zf.size)
    edged = np.zeros(zf.size, bool)
    out = {}

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in order:
        parent[i] = i
        r, c = divmod(int(i), W)
        if r in (0, H - 1) or c in (0, W - 1):
            edged[i] = True
            out[i] = 0.0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if not (dr or dc) or not (0 <= rr < H and 0 <= cc < W) or parent[rr * W + cc] < 0:
                    continue
                a, b = find(i), find(rr * W + cc)
                if a == b:
                    continue
                ka = np.inf if edged[a] else zf[peak[a]]
                kb = np.inf if edged[b] else zf[peak[b]]
                lo, hi = (a, b) if ka < kb else (b, a)
                if not edged[lo]:
                    out[peak[lo]] = zf[peak[lo]] - zf[i]
                parent[lo] = hi
                if not edged[hi] and edged[lo]:
                    pass
                edged[hi] |= edged[lo]
        root = find(i)
        if edged[root] and peak[root] not in out:
            out[peak[root]] = zf[peak[root]] - zf[i]   # first reached the edge here
    return [(int(p) // W, int(p) % W, float(zf[p]), float(pr)) for p, pr in out.items()]


def bearing(z):
    """Dominant line bearing (deg from N, 0-180) of valleys/ridges: structure tensor of the 40 m-smoothed surface minus its 300 m-sigma
    trend (so the upland ramp and main face do not dominate). Line bearing = gradient bearing + 90. Coherence 0 (no grain) to 1."""
    s = ndimage.gaussian_filter(z, 40 / C) - ndimage.gaussian_filter(z, 300 / C)
    gy, gx = np.gradient(s)
    ge, gn = gx[R0:R1, C0:C1], -gy[R0:R1, C0:C1]     # east, north (row grows southward)
    jee, jnn, jen = (ge * ge).mean(), (gn * gn).mean(), (ge * gn).mean()
    th = 0.5 * np.arctan2(2 * jen, jee - jnn)         # gradient angle, CCW from east
    l2, l1 = np.linalg.eigvalsh([[jee, jen], [jen, jnn]])
    grad_bear = (90 - np.degrees(th)) % 180
    return float((grad_bear + 90) % 180), float((l1 - l2) / (l1 + l2))


def bearing_selftest():
    # NW-SE valleys (lines at bearing 135) must read 135
    yy, xx = np.mgrid[0:200, 0:200] * C
    north = (199 * C - yy)
    zt = 20 * np.sin(2 * np.pi * (xx + north) / np.sqrt(2) / 500)   # constant along x = -north... lines where x + n const: bearing 135
    b, _ = bearing(zt)
    assert abs(b - 135) < 3, b


bearing_selftest()

res = {"method": {
    "box": "2500-4000 E, 0-2500 N (cols 125-199, rows 75-199 north-up, 20 m cells)",
    "floor": f"grey opening, {OPEN_M:.0f} m square, on the whole Patch; hill cell = z - floor > {HILL_M} m",
    "prominence": "union-find on the whole Patch 20 m grid (8-neighbour); peak minus highest saddle to higher ground; touching the Patch edge counts as higher ground",
    "hills": f"peaks inside the box with prominence >= {PROM_M} m",
    "bearing": "structure tensor of (gauss 40 m - gauss 300 m) in the box; line bearing deg from N, 0-180 (135 = NW-SE); coherence 0-1",
}}
masks = {}
for nm, z in grids.items():
    hill = (z - floor_of(z))[R0:R1, C0:C1] > HILL_M
    masks[nm] = hill
    pk = [p for p in prominences(z) if R0 <= p[0] < R1 and C0 <= p[1] < C1]
    top = max(pk, key=lambda p: p[2])
    big = sorted([p for p in pk if p[3] >= PROM_M], key=lambda p: -p[3])
    b, coh = bearing(z)
    box = z[R0:R1, C0:C1]
    xy = lambda p: (int(p[1] * C + 10), int((199 - p[0]) * C + 10))
    res[nm] = dict(hill_share=round(float(hill.mean()), 3), highest_peak_m=round(top[2], 1), highest_peak_prom_m=round(top[3], 1),
                   highest_peak_xy_m=list(xy(top)), highest_peak_on_patch_edge=bool(top[1] == 199 or top[0] == 199),
                   # check 4: C3's highest box cell is on the east edge (ground rises off-Patch), prominence 0 there by the edge rule,
                   # so the most prominent hill is reported too
                   most_prominent=dict(z=round(big[0][2], 1), prom=round(big[0][3], 1), xy=list(xy(big[0]))) if big else None,
                   relief_p90_p10_m=round(float(np.percentile(box, 90) - np.percentile(box, 10)), 1),
                   hills_prom15=len(big),
                   hills_list=[dict(x=xy(p)[0], y=xy(p)[1], z=round(p[2], 1), prom=round(p[3], 1)) for p in big],
                   bearing_deg=round(b, 1), coherence=round(coh, 2),
                   box_p10_m=round(float(np.percentile(box, 10)), 1), box_p90_m=round(float(np.percentile(box, 90)), 1))
(OUT / "numbers.json").write_text(json.dumps(res, indent=1))

ls = LightSource(315, 45)
lo = min(g[R0:R1, C0:C1].min() for g in grids.values())
hi = max(g[R0:R1, C0:C1].max() for g in grids.values())


def shade(ax, z, ext, lvls):
    ax.imshow(ls.hillshade(z, vert_exag=2, dx=C, dy=C), cmap="gray", extent=ext, vmin=0, vmax=1)
    ax.contour(z, levels=lvls, colors="sienna", linewidths=0.35, extent=ext, origin="upper")


title = lambda nm: nm if nm == "C3" else "Seed " + nm
fig, axs = plt.subplots(1, 4, figsize=(14, 6.2))
for ax, nm in zip(axs, names):
    z = grids[nm][R0:R1, C0:C1]
    ext = (2500, 4000, 0, 2500)
    shade(ax, z, ext, np.arange(np.floor(lo / 10) * 10, hi + 10, 10))
    ax.contour(masks[nm].astype(float), levels=[0.5], colors="cyan", linewidths=0.9, extent=ext, origin="upper")
    for h in res[nm]["hills_list"]:
        ax.plot(h["x"], h["y"], "r^", ms=6)
        ax.annotate(f'{h["prom"]:.0f}', (h["x"], h["y"]), color="red", fontsize=8, xytext=(3, 3), textcoords="offset points")
    ax.set_title(f"{title(nm)}  ({z.min():.0f}-{z.max():.0f} m)")
    ax.set_xlabel("E (m)")
axs[0].set_ylabel("N (m)")
fig.suptitle("SE box 2500-4000 E, 0-2500 N. Hillshade 315/45 x2, 10 m contours (shared levels). "
             "Cyan = >15 m above 1 km opening floor; red = peaks with prominence >= 15 m (label = prominence)")
fig.tight_layout()
fig.savefig(OUT / "se_box_4panel.jpg", dpi=100, pil_kwargs={"quality": 85})

fig, axs = plt.subplots(1, 4, figsize=(14, 3.9))
alo = min(g.min() for g in grids.values())
ahi = max(g.max() for g in grids.values())
for ax, nm in zip(axs, names):
    shade(ax, grids[nm], (0, 4000, 0, 4000), np.arange(np.floor(alo / 20) * 20, ahi + 20, 20))
    ax.add_patch(Rectangle((2500, 0), 1500, 2500, fill=False, ec="yellow", lw=1.5))
    ax.set_title(title(nm))
    ax.tick_params(labelsize=7)
fig.suptitle("Whole Patch, hillshade + 20 m contours, SE box in yellow")
fig.tight_layout()
fig.savefig(OUT / "se_whole_patch_4panel.jpg", dpi=100, pil_kwargs={"quality": 85})

fig, axs = plt.subplots(2, 1, figsize=(13, 7), sharex=True)
xs = np.arange(100, 200) * C + 10
for ax, y in zip(axs, (1750, 750)):
    r = 199 - int(y // C)
    for nm, col in zip(names, ("black", "tab:blue", "tab:orange", "tab:green")):
        ax.plot(xs, grids[nm][r, 100:200], color=col, lw=2.4 if nm == "C3" else 1.2, label=title(nm))
    ax.axvline(2500, color="grey", ls=":")
    ax.set_title(f"E-W section at y = {y} m N (SE box starts at the dotted line)")
    ax.set_ylabel("height (m)")
    ax.legend(fontsize=8)
axs[1].set_xlabel("E (m)")
fig.tight_layout()
fig.savefig(OUT / "se_sections.jpg", dpi=100, pil_kwargs={"quality": 85})

for p in ("se_box_4panel", "se_whole_patch_4panel", "se_sections"):   # small copies for viewing
    im = Image.open(OUT / f"{p}.jpg")
    im.thumbnail((480, 480))
    im.save(OUT / f"_view_{p}.jpg", quality=80)
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "hills_list"} for k, v in res.items() if k != "method"}, indent=1))
for k in names:
    print(k, res[k]["hills_list"])
