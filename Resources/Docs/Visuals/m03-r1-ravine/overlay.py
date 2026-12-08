"""Trunk line and flat-floor (< 3 deg) band per row: C3, a2_final, an R1 run, on one plot. Usage: overlay.py <run>"""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from relief import visual_audit as va
from relief.tracers import marks, C, Y
from ridges.pictures import hillshade
run = sys.argv[1] if len(sys.argv) > 1 else "r1_try3"
R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
zs = {"C3": va.windows20(("C3",))["C3"], "a2_final": va.to20(va.load_seed(R + "a2_final", 42)), run: va.to20(va.load_seed(R + run, 42))}
col = {"C3": "black", "a2_final": "tab:orange", run: "tab:blue"}
fig, axs = plt.subplots(1, 2, figsize=(9, 5), dpi=100)
axs[0].imshow(hillshade(np.flipud(zs["C3"])), origin="lower", cmap="gray", extent=[0, 4000, 0, 4000], alpha=0.6)
out = {}
for k, z in zs.items():
    m = marks(z); t = m["trunk"]; fl = m["flat"].copy(); fl[:, :60] = False             # floor east of 1.2 km only
    tx = np.array([np.flatnonzero(r).mean() * C if r.any() else np.nan for r in t])
    fx = np.array([np.flatnonzero(r).mean() * C if r.sum() > 5 else np.nan for r in fl])  # flat-floor centre per row
    ys = (np.arange(len(tx)))[::-1] * C
    axs[0].plot(tx, ys, color=col[k], lw=1.5, label=f"{k} trunk")
    axs[1].plot(fx, ys, color=col[k], lw=1.5, label=f"{k} flat-floor centre")
    out[k] = (tx, fx)
for a in axs: a.set_xlim(1200, 4000); a.set_ylim(0, 4000); a.legend(fontsize=7); a.set_aspect("equal")
axs[0].set_title("Trunk river (over C3 hillshade)", fontsize=8); axs[1].set_title("Centre of the flat (< 3 deg) floor per row", fontsize=8)
fig.tight_layout(); fig.savefig(r"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/overlay.jpg", pil_kwargs={"quality": 75})
for y in range(0, 200, 20):
    print(f"y {(199-y)*20:5d}  " + "  ".join(f"{k[:8]} trunk {out[k][0][y]:6.0f} floor {out[k][1][y]:6.0f}" for k in out))
