import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1]))
from consts import CELL, PATCH  # noqa: E402
from stack import build_state  # noqa: E402

RING = round(500.0 / CELL)
N = round(PATCH / CELL) + 2 * RING

DIALS = dict(bearing=90.0, intensity=0.5, layerThickness=100.0, foldAmplitude=0.0, foldWavelength=2000.0,
             graniteShare=0.1, count=0.0, noiseAmplitude=0.0, ringWidth=500.0, alongRidgeNoise=0.0,
             kCap=1e-6, kBase=5e-6)
rng = lambda s=42: np.random.default_rng(s)


def kmap(st):
    n = round(len(st.granite) ** 0.5)
    return st.lith["K_sp"].reshape(n, n)


# 1 shape (also times setup, req 7)
t0 = time.time()
st = build_state(DIALS, rng())
print(f"7. setup time ring 500 m: {time.time() - t0:.2f} s (budget 30 s)")
assert st.grid.number_of_node_rows == N and st.grid.number_of_node_columns == N and st.ring == RING
assert st.granite.shape == (N * N,) and st.uplift_shape.shape == (N * N,)
assert st.grid.at_node["topographic__elevation"].shape == (N * N,)
print("1. shape ok")

# 2 seed (noise on so start heights depend on Seed)
nz = dict(DIALS, noiseAmplitude=5.0)
a, b, c = (build_state(nz, rng(s)) for s in (42, 42, 43))
za, zb, zc = (s.grid.at_node["topographic__elevation"] for s in (a, b, c))
assert np.array_equal(za, zb) and np.array_equal(a.granite, b.granite)
assert not np.array_equal(za, zc) and not np.array_equal(a.granite, c.granite)
print("2. same Seed identical, Seed 43 differs ok")

# 2b flat start: uniform 0..amp per cell, not smoothed, amplitude 0 is exactly flat
z1 = build_state(dict(DIALS, noiseAmplitude=1.0), rng()).grid.at_node["topographic__elevation"].reshape(N, N)
assert z1.min() >= 0 and z1.max() <= 1.0 and z1.max() > 0.99 and abs(z1.mean() - 0.5) < 0.02, (z1.min(), z1.max(), z1.mean())
corr = np.corrcoef(z1[:, :-1].ravel(), z1[:, 1:].ravel())[0, 1]
assert abs(corr) < 0.05, corr
assert np.array_equal(z1, build_state(dict(DIALS, noiseAmplitude=1.0), rng()).grid.at_node["topographic__elevation"].reshape(N, N))
assert not build_state(DIALS, rng()).grid.at_node["topographic__elevation"].any()
print(f"2b. start surface in [{z1.min():.3f}, {z1.max():.3f}], neighbour correlation {corr:+.3f}, amp 0 flat ok")

# 3 stripes: bearing 90 -> dip direction west, so dip runs along a row (x); strike runs along a column
K = kmap(st)
assert set(np.unique(K)) == {1e-6, 5e-6}, np.unique(K)
dip = np.radians(10 + 35 * DIALS["intensity"])
expect = 2 * DIALS["layerThickness"] / np.tan(dip)
row = (K[N // 2] == DIALS["kCap"]).astype(float)
edges = np.flatnonzero(np.diff(row) > 0) * CELL  # starts of each cap band, metres
assert len(edges) >= 5, len(edges)
period = np.diff(edges).mean()
assert abs(period - expect) / expect < 0.15, (period, expect)
assert (K == K[N // 2][None, :]).all(), "K varies along strike"
print(f"3. stripe repeat {period:.1f} m vs expected {expect:.1f} m ({100 * (period - expect) / expect:+.1f}%), constant along strike ok")

# 4 granite
for share in (0.1, 0.3):
    g = build_state(dict(DIALS, graniteShare=share), rng()).granite
    area = g.sum() * CELL**2
    assert abs(area - share * 16e6) / (share * 16e6) < 0.05, (share, area)
assert not build_state(dict(DIALS, graniteShare=0.0), rng()).granite.any()
print("4. granite area within 5%, share 0 empty ok")

# 5 fold
Kf = kmap(build_state(dict(DIALS, foldAmplitude=150.0), rng()))
K0 = kmap(build_state(dict(DIALS, foldAmplitude=0.0), rng()))
assert not np.array_equal(Kf, K0) and np.array_equal(K0, K)
print("5. fold changes stripes, amplitude 0 identical ok")

# 6 dome
try:
    build_state(dict(DIALS, count=1.0), rng())
    raise AssertionError("count 1 accepted")
except NotImplementedError:
    print("6. dome count>0 raises NotImplementedError ok")
