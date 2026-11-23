import sys; sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import ndimage as ndi
from relief import c3_features as F
V = F.OUT / "view"; V.mkdir(exist_ok=True)
def one(name, draw):
    fig = plt.figure(figsize=(4.8, 4.8), dpi=100); ax = fig.add_axes([0.08, 0.06, 0.9, 0.88]); draw(ax)
    fig.savefig(V / f"{name}.jpg", dpi=100, pil_kwargs={"quality": 70}); plt.close(fig)
z = F.read(F.C3); cell = 10.0; ext = [0, 4000, 0, 4000]
s, asp = F.slope_aspect(z, cell); prof, plan = F.curvatures(z, cell)
filled, acc, rec, bearing = F.flow(z, cell)
for az in (315, 45, 135, 225):
    one(f"c3_hs_{az}", lambda a, az=az: (a.imshow(F.hillshade(z, cell, az), cmap="gray", extent=ext), a.set_title(f"C3 sun {az}", fontsize=8)))
one("c3_cliff_contours", lambda a: (a.imshow(F.hillshade(z, cell), cmap="gray", extent=ext), a.contour(np.flipud(s > 30), [0.5], colors="r", linewidths=.5, extent=ext, origin="lower"), a.contour(np.flipud(z), np.arange(300, 950, 25), colors="c", linewidths=.3, extent=ext, origin="lower"), a.set_title("C3 cliff>30 red, 25 m contours", fontsize=8)))
v = np.nanpercentile(np.abs(plan), 97)
one("c3_plan_curv", lambda a: (a.imshow(plan, cmap="RdBu_r", vmin=-v, vmax=v, extent=ext), a.set_title("C3 plan curvature red spur blue hollow", fontsize=8)))
v2 = np.nanpercentile(np.abs(prof), 97)
one("c3_prof_curv", lambda a: (a.imshow(prof, cmap="RdBu_r", vmin=-v2, vmax=v2, extent=ext), a.set_title("C3 profile curvature red convex", fontsize=8)))
rel = (bearing - F.STRIKE) % 180; ang = np.minimum(rel, 180 - rel)
one("c3_channels", lambda a: (a.imshow(F.hillshade(z, cell), cmap="gray", extent=ext, alpha=.7), a.imshow(np.where(acc > 2e4, ang, np.nan), cmap="viridis", vmin=0, vmax=90, extent=ext), a.set_title("C3 channels: yellow across strike, purple along", fontsize=8)))
one("c3_slope", lambda a: (a.imshow(s, cmap="magma", vmin=0, vmax=45, extent=ext), a.set_title("C3 slope 0-45 deg", fontsize=8)))
# ring
zr = F.read_ring(); extr = [-4000, 8000, -4000, 8000]
hs = F.hillshade(np.nan_to_num(zr, nan=np.nanmean(zr)), 20.0); hs[np.isnan(zr)] = np.nan
fr, ar, rr, br = F.flow(zr, 20.0)
box = lambda a: a.add_patch(plt.Rectangle((0, 0), 4000, 4000, fill=False, ec="y", lw=1.2))
one("ring_hs", lambda a: (a.imshow(hs, cmap="gray", extent=extr), box(a), a.set_title("12 km ring, C3 yellow, A blank", fontsize=8)))
one("ring_contours", lambda a: (a.imshow(hs, cmap="gray", extent=extr, alpha=.5), a.contour(np.flipud(zr), np.arange(250, 1150, 50), cmap="terrain", linewidths=.4, extent=extr, origin="lower"), box(a), a.set_title("ring 50 m contours", fontsize=8)))
one("ring_streams", lambda a: (a.imshow(hs, cmap="gray", extent=extr, alpha=.6), a.imshow(np.where(ar > 2e5, np.log10(ar), np.nan), cmap="Blues", vmin=5, vmax=8, extent=extr), box(a), a.set_title("ring streams >0.2 km2", fontsize=8)))
# stacked sections, C3 and generator, separate
c3 = ndi.zoom(z, 0.5, order=1); g = F.png_field(F.TOOLS / "data/relief_out/generator/seed_42/heightfield.png")
def stack(a, f, t):
    x = np.arange(200) * 20
    for i, r in enumerate(range(10, 200, 30)): a.plot(x, f[r] + (6 - i) * 120, lw=.7)
    a.set_title(t, fontsize=8); a.set_ylim(250, 1700)
one("sec_c3", lambda a: stack(a, c3, "C3 E-W sections, north at top, +120 m each"))
one("sec_gen", lambda a: stack(a, g, "generator s42 E-W sections, same"))
def stackns(a, f, t):
    y = np.arange(200) * 20
    for i, c in enumerate(range(10, 200, 30)): a.plot(y, f[::-1, c] + i * 120, lw=.7)
    a.set_title(t, fontsize=8); a.set_ylim(250, 1700)
one("secns_c3", lambda a: stackns(a, c3, "C3 N-S sections (south left), west at bottom"))
one("secns_gen", lambda a: stackns(a, g, "generator N-S sections, same"))
import os; print({f: os.path.getsize(V / f) // 1024 for f in sorted(os.listdir(V))})
