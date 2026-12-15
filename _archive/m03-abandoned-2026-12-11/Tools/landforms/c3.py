"""Build the C3 ranges: measure C3 (the tuning window) and write the measurement plus c3-ranges.schema.json.

Run: Tools/.venv/Scripts/python.exe Tools/landforms/c3.py
Only C3 is read; the bounds come from Tools/data/tuning.json.
"""
import json
from pathlib import Path

import numpy as np
import rasterio
from rasterio.windows import from_bounds

import measure as m

ROOT = Path(__file__).resolve().parents[2]
DEM = ROOT / "Tools" / "data" / "grampians_clip_dem10m.tif"
BOUNDS = json.loads((ROOT / "Tools" / "data" / "tuning.json").read_text())["window"]["bounds_xmin_ymin_xmax_ymax"]
OUT = ROOT / "Tools" / "data" / "landforms_out"
SCHEMA = ROOT / "Resources" / "Schemas" / "landforms" / "c3-ranges.schema.json"


def load_c3():
    with rasterio.open(DEM) as src:
        w = from_bounds(*BOUNDS, transform=src.transform).round_offsets().round_lengths()
        z = src.read(1, window=w, masked=True)
        cell = src.res[0]
    assert z.shape == (400, 400) and not np.ma.is_masked(z), z.shape
    return m.to_20m(np.asarray(z.filled(np.nan), dtype="float64"), cell)


def build_schema(raw):
    props = {}
    for el in sorted({e for e, _ in {**m.WHOLE, **m.INSTANCE}.values()}):
        props[el] = {"type": "object", "additionalProperties": False, "properties": {}, "required": []}
    for k, (el, unit) in {**m.WHOLE, **m.INSTANCE}.items():
        if k in m.WHOLE:
            v = [x for x in raw["subwindows"][k] if np.isfinite(x)]
            if not v:  # C3 has no instance (no broad high ground at the placeholder settings): only "none" passes
                props[el]["properties"][k] = {"type": "null", "description": f"{unit}; C3 has no value: not defined in any sub-window"}
                props[el]["required"].append(k)
                continue
            lo, hi, how = min(v), max(v), f"min to max of {len(v)} sub-windows of C3"
        else:
            v = raw["instances"][k]
            lo, hi, how = np.percentile(v, 10), np.percentile(v, 90), f"p10 to p90 of {len(v)} crests in C3"
        props[el]["properties"][k] = {"type": "number", "minimum": round(float(lo), 4), "maximum": round(float(hi), 4),
                                      "description": f"{unit}; {how}"}
        props[el]["required"].append(k)
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "title": "C3 landform ranges, first slice (E1, E2, E3, E8, E9)", "type": "object",
            "required": ["attributes"],
            "properties": {"attributes": {"type": "object", "additionalProperties": False,
                                          "properties": props, "required": sorted(props)}}}


def main():
    raw = m.measure_field(load_c3())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "c3_measure.json").write_text(json.dumps(m.summarise(raw), indent=2) + "\n", encoding="utf-8")
    SCHEMA.write_text(json.dumps(build_schema(raw), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
