"""Calibration tuning round: run variants of the base recipe in parallel, compare to the tuning window only.

Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/tune.py <round-number> <variants.json>
variants.json: [{"name": "a", "set": {"upliftRate": 5e-5, "kBase": 1e-6}}, ...]  ("set" overrides pinned dial values).

Separation (calibration-method card): the ONLY real-DEM input here is Tools/data/tuning.json. This file has no path to
check.json or to any window except the tuning window. score.py is the only reader of check.json.
Texture: real band power comes from tuning.json; sim band power from each variant's heightfield.tif.
Heights are compared relative to each field's own minimum (author, 2026-11-18). Seed is fixed at 42.
"""
import copy
import json
import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import rasterio

ROOT = Path(__file__).resolve().parents[2]
PY = ROOT / "Tools" / ".venv" / "Scripts" / "python.exe"
TUNING = ROOT / "Tools" / "data" / "tuning.json"          # the only real-DEM file this script reads
BASE = Path(__file__).resolve().parent / "base_recipe.json"
OUT = ROOT / "Tools" / "data" / "sim_out" / "calib"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from dem_stats import SIM_CELL_M, texture_bands  # noqa: E402  (the one measuring function; no DEM is read)

SEED = 42
REL_TOL = 0.15      # scalar statistics: +/-15% of the real (C3) value
HYPSO_TOL = 0.05    # hypsometric integral: absolute
# Texture (detail power by feature size): in tolerance when sim/real is 0.5 to 2. The author's tolerance, no source.
TEXTURE_LO, TEXTURE_HI = 0.5, 2.0
GATED = ["height_m.p5", "height_m.p25", "height_m.p50", "height_m.p75", "height_m.p95", "relief_m.p95_minus_p5",
         "slope.median_degrees", "slope.percentiles_deg.p10", "slope.percentiles_deg.p90", "slope.percentiles_deg.p99",
         "hypsometry.hypsometric_integral"]   # slope p50 is the median, listed once
DIAL_GROUP = {"bearing": "squeeze", "intensity": "squeeze", "layerThickness": "squeeze", "noiseAmplitude": "startsurface",
              "ringWidth": "startsurface", "rainfall": "erosion", "kCap": "erosion", "kBase": "erosion",
              "diffusivity": "erosion", "upliftRate": "uplift", "alongRidgeNoise": "uplift", "criticalSlope": "finish",
              "outwashGradientCap": "finish", "screeAmount": "finish", "loopCount": "run", "timeStep": "run",
              "graniteShare": "granite", "foldAmplitude": "folding", "foldWavelength": "folding"}


def get(d, path):
    for k in path.split("."):
        d = d[k]
    return d


def relative_heights(stats):
    """Copy of stats with every height_m value except min/max shifted by the field's own minimum."""
    s = copy.deepcopy(stats)
    lo = s["height_m"]["min"]
    for k in ("p5", "p25", "p50", "p75", "p95", "mean"):
        s["height_m"][k] -= lo
    s["height_m"]["max"] -= lo
    s["height_m"]["min"] = 0.0
    return s


def make_recipe(setv):
    r = json.loads(BASE.read_text("utf-8"))
    r["seed"] = SEED
    for name, v in setv.items():
        r["dials"][DIAL_GROUP[name]][name] = {"mode": "pinned", "value": v}
    return r


def run_variant(rdir, v):
    d = rdir / v["name"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "recipe.in.json").write_text(json.dumps(make_recipe(v["set"]), indent=2), "utf-8")
    p = subprocess.run([str(PY), str(ROOT / "Tools" / "sim" / "run.py"), str(d / "recipe.in.json"), "--out", str(d)],
                       capture_output=True, text=True)
    (d / "run.log").write_text(p.stdout + p.stderr, "utf-8")
    return d, p.returncode


def evaluate(stats_path, real, real_texture, heightfield_path):
    sim = relative_heights(json.loads(Path(stats_path).read_text("utf-8"))["stats"])
    rows = []
    for k in GATED:
        a, b = get(real, k), get(sim, k)
        tol = HYPSO_TOL if k.endswith("integral") else REL_TOL * abs(a)
        rows.append({"stat": k, "real": a, "sim": b, "gap": b - a, "tol": tol, "ratio": (b - a) / tol, "ok": abs(b - a) <= tol})
    with rasterio.open(heightfield_path) as src:
        assert src.res[0] == SIM_CELL_M, f"sim cell {src.res[0]} m, tuning stats are at {SIM_CELL_M} m"
        sim_texture = texture_bands(src.read(1).astype("float64"), src.res[0])
    for band, a in real_texture.items():
        q = sim_texture[band] / a   # sim / real
        # "ratio" is the gap over tolerance: |log2(q)| is 1.0 exactly at q = 0.5 or 2, like the other rows
        rows.append({"stat": f"texture {band}", "real": a, "sim": sim_texture[band], "sim_over_real": q,
                     "ratio": abs(math.log2(q)), "ok": TEXTURE_LO <= q <= TEXTURE_HI})
    return rows


def main(rnd, vfile):
    real_stats = json.loads(TUNING.read_text("utf-8"))["stats"]
    real = relative_heights(real_stats)
    real_texture = real_stats["texture_power"]
    variants = json.loads(Path(vfile).read_text("utf-8"))
    rdir = OUT / f"r{int(rnd):02d}"
    rdir.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        runs = list(ex.map(lambda v: run_variant(rdir, v), variants))
    results = {}
    for v, (d, code) in zip(variants, runs):
        if code != 0:
            results[v["name"]] = {"error": (d / "run.log").read_text("utf-8")[-400:]}
            continue
        rows = evaluate(d / "stats.json", real, real_texture, d / "heightfield.tif")
        results[v["name"]] = {"set": v["set"], "rows": rows, "n_ok": sum(r["ok"] for r in rows), "n": len(rows),
                              "loss": sum(abs(r["ratio"]) for r in rows) / len(rows)}
    (rdir / "result.json").write_text(json.dumps(results, indent=1), "utf-8")
    names = [n for n in results if "rows" in results[n]]
    print(f"round {rnd}: {'variant':<10}{'in tol':>8}{'loss':>8}   (loss = mean |gap|/tolerance; 1.0 = at tolerance)")
    for n in names:
        print(f"  {n:<16}{results[n]['n_ok']:>2}/{results[n]['n']:<5}{results[n]['loss']:>8.2f}   {results[n]['set']}")
    for n in results:
        if "error" in results[n]:
            print("  FAILED", n, results[n]["error"])
    print(f"{'stat':<34}{'real':>9}" + "".join(f"{n:>10}" for n in names))
    for i, row in enumerate(results[names[0]]["rows"]):
        if "sim_over_real" in row:   # texture rows: real column is 1 by definition, sim column is the ratio
            print(f"{row['stat'] + ' (sim/real)':<34}{1:>9.4g}" + "".join(f"{results[n]['rows'][i]['sim_over_real']:>10.4g}" for n in names))
        else:
            print(f"{row['stat']:<34}{row['real']:>9.4g}" + "".join(f"{results[n]['rows'][i]['sim']:>10.4g}" for n in names))


if __name__ == "__main__":
    main(*sys.argv[1:3])
