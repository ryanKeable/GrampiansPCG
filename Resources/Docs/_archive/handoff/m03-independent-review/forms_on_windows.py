"""Review check: do the form measures (Tools/relief/forms.py numbers()) read sensibly on C2-C6 and the old failed fields,
and do the real windows share C3's 'directions'? Read-only use of repo code."""
import json, sys
from pathlib import Path
import numpy as np, rasterio
from rasterio.windows import from_bounds
ROOT = Path(sys.argv[1]); T = ROOT / "Tools"
sys.path[:0] = [str(T), str(T / "landforms")]
import measure as m
from relief import forms
D = T / "data"
meta = json.load(open(D / "windows_candidates.json"))["windows"]
F = {}
with rasterio.open(D / "grampians_clip_dem10m.tif") as src:
    for n in ("C2", "C3", "C4", "C5", "C6"):
        w = from_bounds(*meta[n]["window"]["bounds_xmin_ymin_xmax_ymax"], transform=src.transform).round_offsets().round_lengths()
        F[n] = m.to_20m(src.read(1, window=w).astype("float64")[:400, :400], 10.0)
for lab, rel in [("ridges iter10", "ridges_out/iter_10/heightfield.tif"), ("calib n400", "sim_out/converge/n400/heightfield.tif"),
                 ("flat top", "erosion_out/final_seed42/heightfield.tif")]:
    with rasterio.open(D / rel) as s: F[lab] = s.read(1).astype(float)[:200, :200]
z = np.load(D / "relief_out/erosion/seed_42/z_eroded.npy"); F["procgen p10"] = z[:200, :200].astype(float)
out = {}
for k, z in F.items():
    try: out[k] = forms.numbers(z, forms.marks(z))
    except Exception as e: out[k] = {"error": repr(e)[:200]}
keys = ["crest_fall_m_per_km", "crest_swing_m (x at 3200 N minus x at 200 N)", "crest_wobble_std_m (height minus straight fall)",
        "face_width_north_m", "face_width_south_m", "cliff_cells_north_over_south", "floor_share", "east_third_relief_p90_p10_m"]
print("field".ljust(14), *[k.split(" ")[0][:14].rjust(14) for k in keys])
for k, v in out.items():
    print(k.ljust(14), *[(f"{v[q]:14.2f}" if q in v else "err".rjust(14)) for q in keys])
json.dump(out, open(Path(__file__).with_name("forms_on_windows.json"), "w"), indent=1, default=float)
