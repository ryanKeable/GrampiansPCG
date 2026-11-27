"""Full-Patch shaded relief: C3 | baseline_d1 Seed 42 | l1_try3 Seed 42, plus try3 - baseline. All 20 m, north-up, one light, one colour range."""
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
sys.path.insert(0, ".")
from relief import visual_audit as VA
c3 = VA.windows20(("C3",))["C3"]
b = VA.to20(VA.load_seed("data/relief_out/baseline_d1", 42))
t = VA.to20(VA.load_seed("data/relief_out/l1_try3", 42))
z0 = min(g.min() for g in (c3, b, t)); z1 = max(g.max() for g in (c3, b, t))
ls = LightSource(315, 40)
fig, ax = plt.subplots(2, 2, figsize=(14, 14))
for a, g, title in zip(ax.flat[:3], (c3, b, t), ("C3 (real, Vicmap)", "Seed 42 baseline (8ceab94)", "Seed 42 west lowland try 3")):
    a.imshow(ls.shade(g, plt.cm.terrain, vmin=z0, vmax=z1, vert_exag=2, dx=20, dy=20, blend_mode="soft"), extent=(0, 4, 0, 4))
    a.set_title(f"{title}   {g.min():.0f}-{g.max():.0f} m", fontsize=11); a.set_xlabel("km (west -> east)")
d = t - b; m = np.nanpercentile(abs(d), 99)
im = ax[1, 1].imshow(d, cmap="RdBu", vmin=-m, vmax=m, extent=(0, 4, 0, 4))
ax[1, 1].set_title("try 3 minus baseline (m): red = lowered, blue = raised", fontsize=11)
fig.colorbar(im, ax=ax[1, 1], fraction=0.046)
fig.suptitle(f"Full-Patch shaded relief, same light (NW, 40 deg), same colours ({z0:.0f}-{z1:.0f} m), 20 m grid", fontsize=13)
fig.tight_layout(); fig.savefig("../Resources/Docs/Visuals/m03-l1t3-relief-compare.png", dpi=100)
print(c3.shape, b.shape, t.shape, round(float(d.min())), round(float(d.max())))
