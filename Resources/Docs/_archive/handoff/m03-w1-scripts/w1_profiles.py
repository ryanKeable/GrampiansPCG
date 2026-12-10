"""W1 profile picture: median height below the tracked crest and slope, 0-1000 m west, per third. C3 vs a2_final vs the given runs.
Usage (from Tools/): python w1_profiles.py OUT.png RUN [RUN ...]"""
import sys
from pathlib import Path
sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from relief import measures, visual_audit as VA

C, N = 20.0, 51   # 20 m cells, 0-1000 m
O = Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\relief_out")


def prof(z):
    rows, cols = measures.crest(z)
    n = z.shape[0]
    out = []
    for t in range(3):
        k = (rows >= t * n // 3) & (rows < (t + 1) * n // 3) & (cols >= N)
        r, c = rows[k], cols[k]
        out.append(np.array([np.median(z[r, c - o] - z[r, c]) for o in range(N)]))
    return out


fields = [("C3", VA.windows20()["C3"], "k", 2.2), ("a2_final (before)", measures.seed_grid(O / "a2_final", 42), "tab:blue", 1.4)]
for run, col in zip(sys.argv[2:], ("tab:orange", "tab:red", "tab:green")):
    fields.append((run, measures.seed_grid(O / run, 42), col, 1.4))
x = np.arange(N) * C
fig, ax = plt.subplots(2, 3, figsize=(15, 8), sharex=True)
for name, z, col, lw in fields:
    for t, p in enumerate(prof(z)):
        ax[0, t].plot(x, p, color=col, lw=lw, label=name)
        s = np.degrees(np.arctan(np.abs(np.gradient(p, C))))
        ax[1, t].plot(x, s, color=col, lw=lw)
for t, th in enumerate(measures.THIRDS):
    ax[0, t].set_title(f"{th} third")
    ax[0, t].axvspan(0, 200, color="orange", alpha=0.12)
    ax[1, t].axvspan(0, 200, color="orange", alpha=0.12)
    ax[1, t].set_xlabel("m west of the tracked crest")
ax[0, 0].set_ylabel("height relative to crest (m)")
ax[1, 0].set_ylabel("slope (deg)")
ax[0, 0].legend(fontsize=8)
fig.suptitle("W1 west crest shoulder, Seed 42: median per third (orange band: C3's steep top, 0-200 m)")
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=90)
