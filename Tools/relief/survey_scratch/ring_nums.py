import sys, json; sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import numpy as np
from scipy import ndimage as ndi
from relief import c3_features as F
z = F.read_ring(); cell = 20.0
filled, acc, rec, bearing = F.flow(z, cell)
nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
h, w = z.shape
def xy(r, c): return (int(c * 20 - 4000), int(8000 - r * 20))
# trace the 3 biggest outlets' main stems upstream (follow the donor with the biggest area)
donors = {}
for r in range(h):
    for c in range(w):
        k = rec[r, c]
        if k >= 0: donors.setdefault((r + nb[k][0], c + nb[k][1]), []).append((r, c))
outlets = [(r, c) for r in range(h) for c in range(w) if rec[r, c] < 0 and not np.isnan(z[r, c])]
outlets.sort(key=lambda p: -acc[p])
stems = []
for o in outlets[:4]:
    path = [o]; p = o
    while p in donors:
        p = max(donors[p], key=lambda q: acc[q]);
        if acc[p] < 2e5: break
        path.append(p)
    pts = path[::max(1, len(path) // 12)]
    L = len(path) * 20.0
    a, b = path[0], path[-1]
    straight = np.hypot(a[0] - b[0], a[1] - b[1]) * 20.0
    stems.append({"outlet_xy": xy(*o), "area_km2": round(float(acc[o]) / 1e6, 1), "head_xy": xy(*path[-1]), "length_m": L, "sinuosity": round(L / max(straight, 1), 2), "points_xy_downstream_last": [xy(*q) for q in pts], "height_at_points": [round(float(z[q]), 0) for q in pts]})
# ridge lines: per row, local maxima with prominence > 80 m over a 1 km window
ridges = []
for r in range(0, h, 50):
    row = z[r]; m = ndi.maximum_filter1d(np.nan_to_num(row, nan=-1), 51); lo = ndi.minimum_filter1d(np.nan_to_num(row, nan=1e4), 101)
    pk = [c for c in range(1, w - 1) if row[c] == m[c] and row[c] - lo[c] > 80]
    ridges.append({"north_m": 8000 - r * 20, "peaks_east_m_and_height": [(int(c * 20 - 4000), int(row[c])) for c in pk]})
print(json.dumps({"main_stems": stems, "ridge_peaks_by_row": ridges}, indent=0))
