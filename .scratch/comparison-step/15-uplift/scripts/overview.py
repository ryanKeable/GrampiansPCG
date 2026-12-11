import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import *
a = load()
R0, R1, C0, C1 = 2600, 4600, 1800, 3800
z = block_mean(a[R0:R1, C0:C1], 2)
hs = hillshade(z, 20.0)
fig, ax = plt.subplots(figsize=(10, 10))
ax.imshow(hs, cmap="gray", extent=[C0, C1, R1, R0])
for name, (r, c) in {"C3": (3600, 2800), "C5": (2800, 2800)}.items():
    ax.add_patch(plt.Rectangle((c, r), 400, 400, fill=False, ec="r")); ax.text(c, r, name, color="r")
cs = ax.contour(np.linspace(C0, C1, z.shape[1]), np.linspace(R0, R1, z.shape[0]), z, levels=range(200, 1200, 100), colors="y", linewidths=0.4)
ax.clabel(cs, fontsize=6)
fig.savefig("../out/overview.png", dpi=90)
