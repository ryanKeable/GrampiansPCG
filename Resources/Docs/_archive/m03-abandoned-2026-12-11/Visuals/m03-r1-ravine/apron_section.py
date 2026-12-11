"""Apron and ravine vs C3: (1) close-up hillshade + 10 m contours; (2) mean cross-section from the cliff foot east, per third. Usage: apron_section.py <run>"""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from relief import visual_audit as va
from relief.tracers import marks, C
from ridges.pictures import hillshade
RUN = sys.argv[1] if len(sys.argv) > 1 else "t1_try1"
R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
O = r"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/"
zs = {"C3": va.windows20(("C3",))["C3"], RUN: va.to20(va.load_seed(R + RUN, 42))}
fig, axs = plt.subplots(1, 2, figsize=(10, 7), dpi=100)
for ax, (k, z) in zip(axs, zs.items()):
    ax.imshow(hillshade(z), cmap="gray", extent=[0, 4000, 0, 4000], origin="upper", vmin=0, vmax=1)
    xs = np.arange(z.shape[1]) * C; ys = np.arange(z.shape[0])[::-1] * C
    lv = np.arange(np.floor(z.min() / 10) * 10, z.max(), 10)
    ax.contour(xs, ys, z, lv, colors="k", linewidths=[0.8 if l % 50 == 0 else 0.25 for l in lv])
    ax.set_xlim(1000, 4000); ax.set_ylim(0, 4000); ax.set_title(f"{k}: 10 m contours", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig(O + f"apron_closeup_{RUN}.jpg", pil_kwargs={"quality": 72}); plt.close(fig)
fig, axs = plt.subplots(1, 3, figsize=(12, 3.6), dpi=100, sharey=True)
d = np.arange(-200, 2201, 20)
for k, z in zs.items():
    m = marks(z); f = m["cliff_foot"]
    for i, ax in enumerate(axs):
        rows = range(i * z.shape[0] // 3, (i + 1) * z.shape[0] // 3)
        prof = []
        for r in rows:
            if np.isnan(f[r]): continue
            xi = f[r] + d / C
            ok = (xi >= 0) & (xi < z.shape[1] - 1)
            p = np.full(d.size, np.nan); p[ok] = np.interp(xi[ok], np.arange(z.shape[1]), z[r]) - np.interp(f[r], np.arange(z.shape[1]), z[r])
            prof.append(p)
        p = np.nanmean(prof, 0); ax.plot(d, p, label=k)
        t = np.nanmean([np.flatnonzero(m["trunk"][r]).mean() * C - f[r] * C for r in rows if m["trunk"][r].any() and not np.isnan(f[r])])
        ax.axvline(t, ls=":", color=ax.lines[-1].get_color())
        ax.set_title(["north", "middle", "south"][i] + " third (dotted = mean trunk)", fontsize=8)
        print(f"{k:8s} {['north','middle','south'][i]:6s} trunk {t:5.0f} m from foot; drop foot->trunk {np.interp(t, d, p):6.1f} m; min {np.nanmin(p):6.1f} at {d[np.nanargmin(p)]}; rise to 2 km {p[-11]:6.1f}")
axs[0].set_ylabel("height above cliff foot (m)"); [a.set_xlabel("m east of the cliff foot") for a in axs]; axs[0].legend(fontsize=7)
fig.tight_layout(); fig.savefig(O + f"apron_section_{RUN}.jpg", pil_kwargs={"quality": 75})
