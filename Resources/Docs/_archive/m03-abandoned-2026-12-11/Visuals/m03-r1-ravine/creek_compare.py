"""Creek and floor, C3 vs a run, same tracer and grid. Usage: creek_compare.py <run>"""
import sys
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from scipy import ndimage as ndi
from relief import visual_audit as va
from relief.tracers import marks, C
RUN = sys.argv[1]; R = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
zs = {"C3": va.windows20(("C3",))["C3"], RUN: va.to20(va.load_seed(R + RUN, 42))}
fig, axs = plt.subplots(1, 3, figsize=(12, 4), dpi=90)
for k, z in zs.items():
    m = marks(z); t = m["trunk"].copy(); t[:, :60] = False                      # east of 1.2 km
    lab = [ndi.label(r)[1] for r in t]                                          # channel count per row
    main = np.array([np.flatnonzero(r)[np.argmin(z[i][r])] * C if r.any() else np.nan for i, r in enumerate(t)])  # lowest trunk cell per row
    ys = np.arange(z.shape[0])[::-1] * C; ok = ~np.isnan(main)
    sm = ndi.uniform_filter1d(np.interp(ys, ys[ok][::-1], main[ok][::-1])[::-1], 25)   # 500 m running mean = the course
    off = main - sm
    # depth: channel vs plain 60-100 m either side
    dep = [np.mean([z[i, max(c - 4, 0)], z[i, min(c + 4, z.shape[1] - 1)]]) - z[i, c] for i, c in enumerate(np.nan_to_num(main / C).astype(int)) if ok[i]]
    fw = np.array([r.sum() * C for r in (m["flat"] & (np.arange(z.shape[1]) >= 60))])
    f = np.abs(np.fft.rfft(np.nan_to_num(off[ok]) - np.nanmean(off[ok]))); fr = np.fft.rfftfreq(ok.sum(), C)
    pk = 1 / fr[1:][np.argmax(f[1:])]
    print(f"{k:8s} swing std {np.nanstd(off):5.1f} m  max {np.nanmax(np.abs(off)):5.0f} m  main wavelength {pk:5.0f} m  "
          f"rows with 2+ channels {np.mean(np.array(lab) >= 2) * 100:4.0f}%  channel depth {np.median(dep):4.1f} m  flat floor width {np.median(fw):5.0f} m")
    axs[0].plot(off, ys, lw=0.9, label=k); axs[1].plot(lab, ys, lw=0.9, label=k); axs[2].plot(fw, ys, lw=0.9, label=k)
axs[0].set_title("creek swing about its 500 m course (m)", fontsize=8); axs[1].set_title("channels per row", fontsize=8); axs[2].set_title("flat (<3 deg) floor width (m)", fontsize=8)
for a in axs: a.legend(fontsize=7); a.set_ylabel("y (m)")
fig.tight_layout(); fig.savefig(rf"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-r1-ravine/creek_compare_{RUN}.jpg", pil_kwargs={"quality": 70})
