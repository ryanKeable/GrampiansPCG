"""Which way the creek's short legs point, vs its 1 km course. Usage: creek_dir.py <run>"""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from scipy import ndimage as ndi
from relief import visual_audit as va
from relief.tracers import marks, C
RUN = sys.argv[1]; R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
zs = {"C3": va.windows20(("C3",))["C3"], RUN: va.to20(va.load_seed(R + RUN, 42))}
fig, axs = plt.subplots(1, 3, figsize=(11, 4.5), dpi=80)
for j, (k, z) in enumerate(zs.items()):
    t = marks(z)["trunk"].copy(); t[:, :60] = False
    path, last = [], None
    for i in range(len(t)):
        if not t[i].any(): continue
        c = np.flatnonzero(t[i]); last = c[np.argmin(z[i, c])] if last is None else c[np.argmin(np.abs(c - last))]
        path.append((i, last))
    ii, cc = np.array(path, float).T; x = cc * C; y = (z.shape[0] - ii) * C
    xs, ys = ndi.uniform_filter1d(x, 4, mode="nearest")[::4], y[::4]               # 80 m legs, 1-cell jitter smoothed
    leg = (np.degrees(np.arctan2(np.diff(xs), np.diff(ys))) + 90) % 180 - 90       # axial bearing from north, + = east
    cx = ndi.uniform_filter1d(x, 50, mode="nearest")[::4]
    crs = (np.degrees(np.arctan2(np.diff(cx), np.diff(ys))) + 90) % 180 - 90
    rel = (leg - crs + 90) % 180 - 90
    print(f"{k:8s} course {np.median(crs):5.1f} deg  legs vs course: median |turn| {np.median(np.abs(rel)):4.1f}  "
          f"share turned left {np.mean(rel < -10) * 100:3.0f}%  right {np.mean(rel > 10) * 100:3.0f}%  "
          f"legs pointing due E-W (|bearing|>70) {np.mean(np.abs(leg) > 70) * 100:3.0f}%")
    axs[2].hist(leg, bins=np.arange(-90, 91, 10), histtype="step", lw=1.2, label=k, density=True)
    a = axs[j]; m = (y > 600) & (y < 1600)
    a.contour(np.arange(z.shape[1]) * C, (z.shape[0] - np.arange(z.shape[0])) * C, z, levels=np.arange(0, 1500, 2), colors="0.6", linewidths=0.3)
    a.plot(x[m], y[m], "b", lw=1.2); a.set_xlim(x[m].mean() - 500, x[m].mean() + 500); a.set_ylim(600, 1600)
    a.set_aspect("equal"); a.set_title(f"{k}: creek 0.6-1.6 km north, same scale", fontsize=8); a.tick_params(labelsize=6)
axs[2].set_title("bearing of 80 m creek legs (0 = north, 90 = east)", fontsize=8); axs[2].legend(fontsize=7)
fig.tight_layout(); fig.savefig(rf"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/creek_dir_{RUN}.jpg", pil_kwargs={"quality": 70})
