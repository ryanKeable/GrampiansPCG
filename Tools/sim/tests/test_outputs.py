"""Plain-assert tests for outputs.py and compare.py.
Run: Tools/.venv/Scripts/python.exe Tools/sim/tests/test_outputs.py
"""
import filecmp
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import numpy as np
import rasterio

HERE = Path(__file__).resolve().parent
SIM = HERE.parent
TOOLS = SIM.parent
for p in (SIM, TOOLS):
    sys.path.insert(0, str(p))

import compare  # noqa: E402
from consts import CELL  # noqa: E402
from outputs import write_outputs  # noqa: E402

REAL = TOOLS / "data" / "window_a_stats.json"
FILES = ["heightfield.tif", "recipe.json", "stats.json", "run_report.json", "hillshade.png"]
RECIPE = {"seed": 42, "dials": {"erosion": {"rainfall": {"mode": "pinned", "value": 860}}}}


def synthetic():
    """400 x 400 surface: tilted ridges plus a little seeded noise, all heights positive."""
    rng = np.random.default_rng(0)
    yy, xx = np.mgrid[0:400, 0:400] * CELL
    return 600 + 120 * np.sin(2 * np.pi * xx / 800) + 40 * np.sin(2 * np.pi * yy / 1500) + 0.01 * xx \
        + rng.normal(0, 0.5, (400, 400))


def report_for(z):
    return {"grid_cells": [400, 400], "cropped_cells": [400, 400], "cell_size_m": CELL, "loop_count": 0,
            "time_step_years": 0.0, "nan_cells": 0, "negative_area_cells": 0, "run_seconds": 0.0}


def key_paths(d, p=""):
    """Every nested dict key path. List contents are not walked."""
    out = set()
    for k, v in d.items():
        out.add(p + k)
        if isinstance(v, dict):
            out |= key_paths(v, p + k + ".")
    return out


def scalars(d, p=""):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from scalars(v, f"{p}{k}.")
        elif isinstance(v, (int, float)):
            yield p + k


def run_compare(a, b):
    return subprocess.run([sys.executable, str(SIM / "compare.py"), str(a), str(b)],
                          capture_output=True, text=True)


def main():
    z = synthetic()
    tmp = Path(tempfile.mkdtemp(prefix="outputs_test_"))
    dir_a, dir_b = tmp / "a", tmp / "b"
    rep = report_for(z)
    stats_ret = write_outputs(dir_a, RECIPE, z, rep, log=lambda *_: None)
    write_outputs(dir_b, RECIPE, z, rep, log=lambda *_: None)
    real = json.loads(REAL.read_text("utf-8"))
    sim = json.loads((dir_a / "stats.json").read_text("utf-8"))

    # 1. Files written
    assert sorted(p.name for p in dir_a.iterdir()) == sorted(FILES), sorted(p.name for p in dir_a.iterdir())
    with rasterio.open(dir_a / "heightfield.tif") as src:
        assert src.dtypes[0] == "float32" and (src.height, src.width) == (400, 400)
        back = src.read(1)
    assert np.array_equal(back, z.astype("float32")), "heightfield does not read back equal"
    assert json.loads((dir_a / "recipe.json").read_text("utf-8")) == RECIPE
    assert json.loads((dir_a / "run_report.json").read_text("utf-8")) == rep
    assert sim["stats"] == json.loads(json.dumps(stats_ret)), "returned stats differ from stats.json"
    png = mpimg.imread(dir_a / "hillshade.png")
    assert png.shape[:2] == (400, 400), png.shape
    print("req 1 PASS: five files, heightfield float32 400x400 reads back equal, recipe equal, report equal")

    # extra: process.npz only when asked, and it holds what was passed
    proc = {"start": np.zeros((4, 4), "float32"), "xsec": np.ones((2, 4), "int8")}
    write_outputs(tmp / "c", RECIPE, z, rep, log=lambda *_: None, process=proc)
    assert sorted(p.name for p in (tmp / "c").iterdir()) == sorted(FILES + ["process.npz"])
    with np.load(tmp / "c" / "process.npz") as npz:
        assert set(npz.files) == set(proc) and np.array_equal(npz["xsec"], proc["xsec"])
    print("extra PASS: process.npz written only when process is given")

    # 2. Same shape as the DEM stats
    assert {"window", "method", "stats"} <= set(sim), sorted(sim)
    assert key_paths(sim["stats"]) == key_paths(real["stats"]), \
        key_paths(sim["stats"]) ^ key_paths(real["stats"])
    print(f"req 2 PASS: stats.json has window/method/stats; {len(key_paths(real['stats']))} nested stat keys equal")

    # 3. Deterministic
    diffs = [f for f in FILES if not filecmp.cmp(dir_a / f, dir_b / f, shallow=False)]
    assert not diffs, f"differ between two writes: {diffs}"
    print("req 3 PASS: two writes give byte-identical files")

    # 4. Compare runs
    out = run_compare(REAL, dir_a / "stats.json")
    assert out.returncode == 0, out.stderr
    lines = out.stdout.splitlines()
    for name in set(scalars(real["stats"])) | set(scalars(sim["stats"])):
        assert any(l.startswith(name) and "not in" not in l for l in lines), f"missing row: {name}"
    assert not any("not in" in l for l in lines), [l for l in lines if "not in" in l]
    print("req 4 PASS: compare exit 0; every scalar listed as real | sim | gap:")
    print(out.stdout)

    # 5. Docstring true: arrays not listed, scalar integral listed, doc says so
    assert "hypsometry.area_share" not in out.stdout and "hypsometry.hypsometric_integral" in out.stdout
    assert "not compared" in compare.__doc__
    print("req 5 PASS: docstring says arrays are not compared; output has no array rows")

    # extra: a scalar present in only one file is reported, not dropped
    partial = dict(sim, stats={**sim["stats"], "extra_only_sim": 1.0})
    pf = tmp / "partial.json"
    pf.write_text(json.dumps(partial), "utf-8")
    out2 = run_compare(REAL, pf)
    assert out2.returncode == 0 and "extra_only_sim" in out2.stdout and "not in real" in out2.stdout
    print("extra PASS: one-sided scalar printed as 'not in real'")


if __name__ == "__main__":
    main()
    print("ALL PASS")
