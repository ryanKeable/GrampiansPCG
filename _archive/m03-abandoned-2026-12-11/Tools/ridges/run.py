"""One iteration: draw, erode, write files and pictures, check against C3.
Run with Tools/ as the working directory: .venv/Scripts/python.exe -m ridges.run <iteration> '<json of dial changes>'
Dial changes are relative to the Params defaults; iteration 10 (the best) is in data/ridges_out/best/result.json under "changes".
"""
import json
import sys
import time
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np

from erosion.outputs import write_outputs
from .c3ref import load_c3
from .model import Params, crop, draw_ridges, erode
from . import pictures as pic

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "landforms"))
import check  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "data" / "ridges_out"
GATE = {  # attribute -> element, the 12 the handoff gates on
    "strike_deg": "E1", "asymmetry": "E1", "against_dip_median_slope_deg": "E1", "with_dip_median_slope_deg": "E1",
    "crest_height_median_m": "E1", "crest_height_max_m": "E1", "local_relief_m": "E2", "valley_floor_slope_deg": "E2",
    "hypsometric_integral": "E2", "drainage_density_km_per_km2": "E8", "stream_bearing_vs_strike_deg": "E8",
    "high_ground_share_percent": "E9",
}


def main(i, changes):
    p = replace(Params(), **changes)
    folder = OUT / f"iter_{i}"
    folder.mkdir(parents=True, exist_ok=True)
    t = time.time()
    z0 = draw_ridges(p)
    frames = erode(p, z0)
    z = frames[1.0]
    write_outputs(z, folder)
    label = f"iter {i}"
    pic.sheet_ridges(crop(p, z0), folder, label)
    pic.sheet_erosion(frames, folder, label)
    pic.sheet_compare(z, np.flipud(load_c3()), folder, label)
    summary, ok = check.check_field(np.flipud(z), f"ridges_iter_{i}")  # check wants row 0 = north, as in the GeoTIFF
    (check.OUT / f"ridges_iter_{i}.json").replace(folder / "landform_check.json")  # keep landforms_out as card 19 left it
    gate = {k: (summary["attributes"][el][k], ok[k]) for k, el in GATE.items()}
    other = {k: v for el, d in summary["attributes"].items() for k, v in d.items() if k not in GATE}
    res = {"iteration": i, "changes": changes, "params": asdict(p), "gate": gate, "passed": sum(v[1] for v in gate.values()),
           "not_gating": other, "seconds": round(time.time() - t, 1)}
    (folder / "result.json").write_text(json.dumps(res, indent=1))
    print(f"iter {i}: {res['passed']}/12 pass, {res['seconds']} s")
    for k, (v, good) in gate.items():
        print(f"  {k:32s} {v!s:>10}  {'pass' if good else 'FAIL'}")
    print("  not gating:", other)


if __name__ == "__main__":
    main(int(sys.argv[1]), json.loads(sys.argv[2]) if len(sys.argv) > 2 else {})
