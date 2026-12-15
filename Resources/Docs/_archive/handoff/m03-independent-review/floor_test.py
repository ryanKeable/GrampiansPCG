"""Check for suggestion 4b (2026-11-23): does a deposition eroder (Landlab SpaceLargeScaleEroder, D8) make a flat floor
where the brief's stage 4 (FastscapeEroder, D8, detachment-limited) makes none?
Same setup as the reviewer's cuesta_test.py (west-dipping hard/soft stack, ratio 30, dip 10, K=1e-5, 1200 steps, 400x400 at 10 m),
plus C3-like edges: south and west open, north and east closed, and a 13 km2 inflow at the north edge east of the scarp.
C3: 21-22 % of cells under 3 deg. Run: Tools/.venv/Scripts/python.exe -I floor_test.py fastscape|space"""
import sys, time
import numpy as np
from landlab import RasterModelGrid
from landlab.components import FlowAccumulator, FastscapeEroder, SpaceLargeScaleEroder, LinearDiffuser
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path

MODE = sys.argv[1]
N, DX, U, KS, D = 400, 10.0, 3e-4, 1e-5, 0.01
DT = float(sys.argv[2]) if len(sys.argv) > 2 else 2000.0
STEPS = int(sys.argv[3]) if len(sys.argv) > 3 else int(1200 * 2000.0 / DT)  # same total time
INFLOW = (sys.argv[4] != "noinflow") if len(sys.argv) > 4 else True
RATIO, DIP, HARD, PERIOD = 30.0, 10.0, 150.0, 600.0
rng = np.random.default_rng(42)
g = RasterModelGrid((N, N), xy_spacing=DX)
z = g.add_zeros("topographic__elevation", at="node"); z += rng.random(z.size)
g.set_closed_boundaries_at_grid_edges(True, True, False, False)  # right, top, left, bottom: east+north closed
q = g.add_ones("water__unit_flux_in", at="node")
inflow = g.find_nearest_node((2800.0, (N - 2) * DX))  # north edge, east of where the scarp grows
q[inflow] = 13e6 / DX**2 if INFLOW else 1.0  # 13 km2 of upstream area (c3-features.md: water also enters from outside)
K = g.add_ones("K", at="node"); K *= KS
x = g.x_of_node
fa = FlowAccumulator(g, flow_director="D8", depression_finder="DepressionFinderAndRouter" if MODE == "space" else None)
if MODE == "space":
    soil = g.add_zeros("soil__depth", at="node"); soil += 0.5
    br = g.add_zeros("bedrock__elevation", at="node"); br[:] = z - soil
    er = SpaceLargeScaleEroder(g, K_sed=3 * KS, K_br=K, F_f=0.0, phi=0.3, H_star=1.0, v_s=1.0, m_sp=0.5, n_sp=1.0)
else:
    er = FastscapeEroder(g, K_sp="K", m_sp=0.5, n_sp=1.0, discharge_field="surface_water__discharge")
ld = LinearDiffuser(g, linear_diffusivity=D)


def hard_mask(cum):
    p = (z - cum) - x * np.tan(np.radians(DIP))
    return np.mod(p, PERIOD) < HARD


t0 = time.time(); cum = 0.0
for i in range(STEPS):
    z[g.core_nodes] += U * DT; cum += U * DT
    if MODE == "space":
        br[g.core_nodes] += U * DT
    K[:] = np.where(hard_mask(cum), KS / RATIO, KS)
    fa.run_one_step(); er.run_one_step(DT)
    if i % 100 == 0 and np.ptp(z[g.core_nodes]) > 5000:
        sys.exit(f"{MODE}: diverged at step {i} (relief {np.ptp(z[g.core_nodes]):.3g} m)")
    if MODE != "space":
        ld.run_one_step(DT)
el = time.time() - t0

Z = z.reshape(N, N)
gy, gx = np.gradient(Z, DX); sl = np.degrees(np.arctan(np.hypot(gx, gy)))
inner = np.zeros_like(Z, bool); inner[20:-20, 20:-20] = True
flat = (sl < 3) & inner
low = Z < np.percentile(Z[inner], 40)  # floor = flat AND low, not flat crest tops
print(f"{MODE}: {el:.0f}s ({el/STEPS*1000:.0f} ms/step); relief {np.ptp(Z[inner]):.0f} m")
print(f"cells < 3 deg: {flat[inner].mean():.3f} (C3 0.21-0.22); of those in the lowest 40 %: {(flat & low)[inner].mean():.3f}")
if MODE == "space":
    S = soil.reshape(N, N)
    print(f"sediment > 2 m on {(S[inner] > 2).mean():.3f} of cells; max {S.max():.0f} m")
az, alt = np.radians(315), np.radians(45)
s = np.arctan(np.hypot(gx, gy))
hs = np.sin(alt) * np.cos(s) + np.cos(alt) * np.sin(s) * np.cos(az - np.arctan2(-gy, gx))
fig, ax = plt.subplots(1, 2, figsize=(8, 4), dpi=90)
ax[0].imshow(hs[::-1], cmap="gray"); ax[0].set_title(f"{MODE} hillshade")
ax[1].imshow((flat & low)[::-1], cmap="gray"); ax[1].set_title("floor: < 3 deg and low")
for a in ax: a.axis("off")
fig.savefig(Path(__file__).with_name(f"floor_{MODE}_dt{int(DT)}{"" if INFLOW else "_noinflow"}.jpg"), bbox_inches="tight")
