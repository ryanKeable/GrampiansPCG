"""Compare several diag.npz runs on detail (power by feature size, before the slope cap) against the real tuning window.
Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/compare_diag.py <diag_dir> [<diag_dir> ...]
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from analyse_diag import CELL, deg, real_window  # noqa: E402
from dem_stats import band_power, psd_radial  # noqa: E402

BANDS = [(20, 50), (50, 200), (200, 1000), (1000, 4000)]


def main(dirs):
    real = real_window()
    rw, rp = psd_radial(real, CELL)
    out = {}
    for d in dirs:
        a = np.load(Path(d) / "diag.npz")
        pre = a["pre"]
        w, p = psd_radial(pre, CELL)
        s = deg(pre)
        out[Path(d).name] = {"power_vs_real_before_cap": {f"{lo}-{hi} m": round(band_power(w, p, lo, hi) / band_power(rw, rp, lo, hi), 6)
                                                           for lo, hi in BANDS},
                             "relief_p95_p5_m": round(float(np.ptp(np.percentile(pre, [5, 95]))), 1),
                             "start_relief_p95_p5_m": round(float(np.ptp(np.percentile(a["z0"], [5, 95]))), 1),
                             "median_slope_deg": round(float(np.median(s)), 2), "share_under_2deg": round(float((s < 2).mean()), 3)}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
