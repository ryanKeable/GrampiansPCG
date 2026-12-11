"""By-row measures of C3 that back the by-eye reading (crest, cliff foot, floor, west-slope valley spacing).
Run from Tools/: .venv/Scripts/python.exe ../Resources/Docs/Visuals/m03-reading/measures.py"""
import numpy as np
from scipy.ndimage import uniform_filter1d
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent))
from pictures import cut, block

z = block(cut("C3", 0, 0, 4, 4), 2)[::-1]  # 20 m, row 0 = south (Patch y)
n = z.shape[0]; m = np.arange(n) * 20 + 10
gy, gx = np.gradient(z, 20)
slope = np.degrees(np.arctan(np.hypot(gx, gy)))
print("y    crestX crestZ  steepest>35deg x-span   floorZmin(x>crest) floorX")
for r in range(5, n, 12):
    c = int(np.argmax(z[r, :150])); s = np.where(slope[r] > 35)[0]
    e = c + int(np.argmin(z[r, c:]))
    print(f"{m[r]:4d} {m[c]:5d} {z[r, c]:6.0f}  {(m[s.min()], m[s.max()]) if len(s) else '-'}  {z[r, e]:6.0f} {m[e]:5d}")
print("\nWest dip slope: valley floors (local minima of z, 60 m smooth) along N-S lines")
for x in (200, 400, 600, 800):
    col = uniform_filter1d(z[:, x // 20], 3)
    mins = [m[i] for i in range(2, n - 2) if col[i] < col[i - 2] - 2 and col[i] < col[i + 2] - 2 and col[i] <= col[i-1] and col[i] <= col[i+1]]
    print(f"x={x}: minima y={mins}  gaps={np.diff(mins).tolist()}")
print("\nEast side: z along E-W rows x=3000..4000")
for y in (500, 1000, 1500, 2000, 2500, 3000, 3500):
    r = y // 20
    print(y, [int(v) for v in z[r, 150::5]])
print("\nfloor share: cells with slope<3deg and z<400:", round(((slope < 3) & (z < 400)).mean(), 3))
