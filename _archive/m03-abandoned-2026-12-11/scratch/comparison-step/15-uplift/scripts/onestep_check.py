"""Diagnostic: from C3 itself, one forward step; where does it move by more than U*dt?"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
import numpy as np
from PIL import Image
import forward as F
dem = np.array(Image.open(F.DEM), dtype=np.float64)[F.R0:F.R1, F.C0:F.C1]; h, w = dem.shape
kinv, A0, S0 = F.invert(dem, 0.45)
fl = np.nanpercentile(kinv, 1); kf = np.where(np.isnan(kinv), np.nanmedian(kinv), np.maximum(kinv, fl))
U = 1e-3; K = U / kf
fixed = np.zeros(h*w, np.bool_); fixed.reshape(h, w)[[0, -1], :] = True; fixed.reshape(h, w)[:, [0, -1]] = True
z = dem.ravel().copy()
for eps in (1e-3, 1e-6):
    f, rec, dist, order = F.route(z, h, w, F.DR, F.DC, F.DD, eps)
    A = F.area(rec, order, F.CELL)
    zz = z.copy(); F.erode(zz, rec, dist, order, A, K, U, 0.45, 1000.0, fixed)
    dz = (zz - z)[~fixed]
    f3, rec3, d3, o3 = F.route(z, h, w, F.DR, F.DC, F.DD, 1e-3)
    print("eps", eps, "same receivers as inversion:", np.mean(rec == rec3), "dz (m) over one 1 kyr step, U*dt = 1 m; pct 1,50,99:", np.percentile(dz, [1, 50, 99]), "min", dz.min(), "max", dz.max(), "max abs", np.abs(dz).max())
    bad = (z - f) != 0
    print("  cells where real z != filled z (pits):", bad.sum(), " cells with dz < -1 m:", (dz < -1).sum())
