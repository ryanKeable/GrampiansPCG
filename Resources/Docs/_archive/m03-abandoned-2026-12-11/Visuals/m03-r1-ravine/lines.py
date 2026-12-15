"""Crest, cliff foot (top of the apron), floor edge and trunk per row: C3 vs Seed 42 a2_final, each against its own straight fit."""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from relief import visual_audit as va
from relief.tracers import marks, C
R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
RUN = sys.argv[1] if len(sys.argv) > 1 else "a2_final"
zs = {"C3": va.windows20(("C3",))["C3"], "Seed 42 a2_final": va.to20(va.load_seed(R + "a2_final", 42))}
if RUN != "a2_final": zs[f"Seed 42 {RUN}"] = va.to20(va.load_seed(R + RUN, 42))
fig, axs = plt.subplots(1, len(zs), figsize=(4.5 * len(zs), 5), dpi=100, sharey=True)
for ax, (k, z) in zip(axs, zs.items()):
    m = marks(z); ys = np.arange(z.shape[0])[::-1] * C
    t = np.array([np.flatnonzero(r).mean() * C if r.any() else np.nan for r in m["trunk"]])
    t[(t < m["floor_edge"] * C - 100)] = np.nan                                 # drop the tracer's jumps onto west-side creeks
    for name, xv, c in [("crest", m["crest"] * C, "red"), ("cliff foot / apron top", m["cliff_foot"] * C, "orange"),
                        ("floor edge", m["floor_edge"] * C, "deepskyblue"), ("trunk", t, "blue")]:
        ok = ~np.isnan(xv) & (ys > 200) & (ys < 3800)
        p = np.polyfit(ys[ok], xv[ok], 1); res = xv[ok] - np.polyval(p, ys[ok])
        ax.plot(xv, ys, color=c, lw=1.2, label=f"{name}: {np.degrees(np.arctan(p[0])):+.0f} deg, in/out {res.std():.0f} m")
        ax.plot(np.polyval(p, ys), ys, color=c, lw=0.6, ls=":")
        print(f"{k:18s} {name:24s} bearing {np.degrees(np.arctan(p[0])):+5.1f} deg  in/out std {res.std():5.0f} m")
    ax.set_xlim(500, 4000); ax.set_ylim(0, 4000); ax.set_aspect("equal"); ax.set_title(k, fontsize=9); ax.legend(fontsize=6, loc="lower right")
fig.suptitle("Each line vs its straight fit (dotted). Bearing = degrees east of north", fontsize=8)
fig.tight_layout(); fig.savefig(rf"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/lines_{RUN}.jpg", pil_kwargs={"quality": 72})
