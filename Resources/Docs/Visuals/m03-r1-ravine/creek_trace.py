"""Follow one creek channel row by row (nearest trunk cell to the last row), then measure its wiggle. Usage: creek_trace.py <run>"""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from scipy import ndimage as ndi
from relief import visual_audit as va
from relief.tracers import marks, C
RUN = sys.argv[1]; R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
zs = {"C3": va.windows20(("C3",))["C3"], RUN: va.to20(va.load_seed(R + RUN, 42))}
fig, axs = plt.subplots(1, 3, figsize=(11, 5), dpi=80, gridspec_kw={"width_ratios": [1, 1, 1.3]})
for j, (k, z) in enumerate(zs.items()):
    t = marks(z)["trunk"].copy(); t[:, :60] = False
    rows = [i for i in range(len(t)) if t[i].any()]
    path, last = [], None
    for i in rows:
        c = np.flatnonzero(t[i])
        last = c[np.argmin(z[i, c])] if last is None else c[np.argmin(np.abs(c - last))]
        path.append((i, last))
    ii, cc = np.array(path).T; x = cc * C; y = (z.shape[0] - ii) * C
    course = ndi.uniform_filter1d(x.astype(float), 50, mode="nearest")      # 1 km running mean = the course
    off = x - course
    zc = np.flatnonzero(np.diff(np.sign(off)) != 0)
    wl = 2 * np.median(np.diff(y[zc][::-1])) if len(zc) > 2 else np.nan       # two crossings = one bend pair
    sinu = np.sum(np.hypot(np.diff(x), np.diff(y))) / np.hypot(x[-1] - x[0], y[-1] - y[0])
    dep = np.median([np.mean([z[i, max(c - 4, 0)], z[i, min(c + 4, z.shape[1] - 1)]]) - z[i, c] for i, c in path])
    n2 = np.mean([ndi.label(t[i])[1] >= 2 for i in rows]) * 100
    print(f"{k:8s} swing std {off.std():4.0f} m  max {np.abs(off).max():4.0f} m  bend wavelength {wl:4.0f} m  "
          f"sinuosity {sinu:4.2f}  2+ channels {n2:3.0f}% of rows  depth {dep:3.1f} m")
    ax = axs[j]; e = ax.imshow(z[:, 60:], cmap="terrain", extent=(1200, z.shape[1] * C, 0, z.shape[0] * C))
    ax.contour(np.arange(60, z.shape[1]) * C, (z.shape[0] - np.arange(z.shape[0])) * C, z[:, 60:], levels=np.arange(0, 1500, 2), colors="k", linewidths=0.2)
    ax.plot(x, y, "b", lw=0.8); ax.set_title(f"{k}: 2 m contours, traced creek", fontsize=8); ax.tick_params(labelsize=6)
    axs[2].plot(off, y, lw=0.9, label=k)
axs[2].set_title("creek swing about its 1 km course (m)", fontsize=8); axs[2].legend(fontsize=7)
fig.tight_layout(); fig.savefig(rf"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/creek_trace_{RUN}.jpg", pil_kwargs={"quality": 70})
