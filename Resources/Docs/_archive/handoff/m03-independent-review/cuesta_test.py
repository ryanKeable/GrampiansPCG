"""Review check of the brief's core bet (stages 1+4): does a west-dipping hard/soft stack under uplift + Landlab stream power
(D8, 400x400 at 10 m, near-flat start <=1 m) grow a cuesta - steep east face, gentle west dip slope - with crests on hard rock?
Placeholder dials, one try, no search. Writes cuesta_<tag>.png + prints numbers."""
import sys, time
import numpy as np
from landlab import RasterModelGrid
from landlab.components import FlowAccumulator, FastscapeEroder, LinearDiffuser
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
N, DX = 400, 10.0
ratio = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
dip = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
DT, U, KS, D = 2000.0, 3e-4, float(sys.argv[4]) if len(sys.argv) > 4 else 2e-6, 0.01
HARD, PERIOD = 150.0, 600.0
rng = np.random.default_rng(42)
g = RasterModelGrid((N, N), xy_spacing=DX)
z = g.add_zeros("topographic__elevation", at="node"); z += rng.random(z.size)
g.set_closed_boundaries_at_grid_edges(False, True, False, True)  # east/west open (right, top, left, bottom)
K = g.add_ones("K", at="node"); K *= KS
x = g.x_of_node
fa = FlowAccumulator(g, flow_director="D8"); fe = FastscapeEroder(g, K_sp="K", m_sp=0.5, n_sp=1.0); ld = LinearDiffuser(g, linear_diffusivity=D)
def hard_mask(cum):
    p = (z - cum) - x * np.tan(np.radians(dip))          # rock-frame height of the layer surface; layers rise to the east = dip west
    return np.mod(p, PERIOD) < HARD
t0 = time.time(); cum = 0.0
for i in range(steps):
    z[g.core_nodes] += U * DT; cum += U * DT
    K[:] = np.where(hard_mask(cum), KS / ratio, KS)
    fa.run_one_step(); fe.run_one_step(DT); ld.run_one_step(DT)
el = time.time() - t0
Z = z.reshape(N, N); H = hard_mask(cum).reshape(N, N)
gy, gx = np.gradient(Z, DX); sl = np.degrees(np.arctan(np.hypot(gx, gy)))
eastf, westf = gx < -0.02, gx > 0.02   # gx<0: ground falls to the east = east-facing
from scipy import ndimage as ndi
crest = (Z == ndi.maximum_filter(Z, 15)) | (Z >= ndi.maximum_filter(Z, size=(1, 41)) - 0.5)
crest &= sl < 60
inner = np.zeros_like(crest); inner[20:-20, 20:-20] = True; crest &= inner
cliff = (sl > 30) & inner
print(f"ratio {ratio} dip {dip} steps {steps}: {el:.0f}s ({el/steps*1000:.0f} ms/step); relief {np.ptp(Z[inner]):.0f} m")
print(f"median slope east-facing {np.median(sl[eastf & inner]):.1f} deg, west-facing {np.median(sl[westf & inner]):.1f} deg; share >30deg {cliff.mean():.3f}")
print(f"hard share: whole {H[inner].mean():.2f}, crest cells {H[crest].mean():.2f}, cliff cells {H[cliff].mean() if cliff.any() else float('nan'):.2f}")
az, alt = np.radians(315), np.radians(45)
hs = np.sin(alt)*np.cos(np.arctan(np.hypot(gx, gy))) + np.cos(alt)*np.sin(np.arctan(np.hypot(gx, gy)))*np.cos(az - np.arctan2(-gy, gx))
fig, ax = plt.subplots(1, 2, figsize=(8, 4), dpi=90)
ax[0].imshow(hs[::-1], cmap="gray"); ax[0].set_title(f"hillshade K ratio {ratio}, dip {dip}"); ax[1].imshow(H[::-1], cmap="gray"); ax[1].set_title("hard rock at surface")
for a in ax: a.axis("off")
fig.savefig(Path(__file__).with_name(f"cuesta_r{int(ratio)}_d{int(dip)}_k{KS:g}.png"), bbox_inches="tight"); 
