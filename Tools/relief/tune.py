"""Tune runner. Card: m03-terrain-modelling-2026-11-11--procgen-relief--tune.
Runs generator + erosion + schema.check on a Seed with dial overrides, writes a side-by-side (hillshade beside C3, same scale and sun) and logs the iteration.
  python -m relief.tune dials                         list every dial with tag and default (writes the list to log.md once)
  python -m relief.tune iter "what and why" k=v ...   one iteration on Seed 42; overrides are CUMULATIVE (full set each time); logs the change versus the last iteration
  python -m relief.tune final                         Seeds 42, 1337, 2026 with the file defaults (untouched): pictures, 16-bit PNGs, schema table
Run from Tools/ with .venv/Scripts/python.exe. Dials in Recipe (generator.py) or Dials (erosion.py), found by name. Seed is the only randomness.
"""
import json
import re
import sys
import time
from dataclasses import fields, replace
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from . import erosion as ero  # noqa: E402
from . import legacy_generator as gen  # noqa: E402
from . import schema  # noqa: E402

OUT = TOOLS / "data" / "relief_out"
TUNE = OUT / "tune"
LOG = OUT / "log.md"
STATE = TUNE / "state.json"


def dial_list():
    """Every dial of Recipe and erosion Dials with its tag from the source comment: [cite], [C3], [PH]."""
    rows = []
    for mod, cls in (("generator.py", gen.Recipe), ("erosion.py", ero.Dials)):
        src = (Path(__file__).parent / mod).read_text(encoding="utf-8").splitlines()
        for f in fields(cls):
            if f.name in ("seed", "forces"):
                continue
            line = next((l for l in src if re.match(rf"\s+{f.name}\s*:", l)), "")
            tag = re.search(r"\[(cite|C3|PH)\]", line)
            rows.append((mod[:-3], f.name, f.default, tag.group(1) if tag else "none"))
    return rows


def split(over):
    names_g = {f.name for f in fields(gen.Recipe)}
    names_e = {f.name for f in fields(ero.Dials)}
    og = {k: v for k, v in over.items() if k in names_g}
    oe = {k: v for k, v in over.items() if k in names_e}
    bad = set(over) - set(og) - set(oe)
    assert not bad, f"unknown dials {bad}"
    return og, oe


def run_seed(seed, over):
    """Returns (z0 crop, z final crop, schema result, seconds). Arrays row 0 = south, Patch 201 x 201."""
    og, oe = split(over)
    r = gen.Recipe(seed=seed, **og)
    d = replace(ero.Dials(), **oe)
    t = time.time()
    z0 = gen.generate(r)
    z, _ = ero.run(r, d, "all", z=z0)
    zc = gen.crop(r, z)
    res = schema.check(np.flipud(zc))
    return r, gen.crop(r, z0), zc, res, time.time() - t


def failing(res):
    return {k: v for k, v in res.items() if not v["pass"]}


def distance(res):
    """Sum over failing rows of how far outside C3's range, in range widths (width floor 1e-3 of the larger bound)."""
    t = 0.0
    for k, v in failing(res).items():
        lo, hi, x = v["lo"], v["hi"], v["value"]
        if lo is None or not np.isfinite(x):
            t += 5.0
            continue
        w = max(hi - lo, 0.05 * max(abs(hi), abs(lo), 1e-9))
        t += (lo - x if x < lo else x - hi) / w
    return t


def fmt_fail(res):
    return "; ".join(f"{k} {v['value']:.4g} (C3 {v['lo']:.4g} to {v['hi']:.4g})" if v["lo"] is not None else f"{k} {v['value']:.4g}" for k, v in failing(res).items())


def full_table(res):
    lines = ["| row | C3 range | value | |", "|---|---|---|---|"]
    for k, v in res.items():
        rng = "none" if v["lo"] is None else f"{v['lo']:.4g} to {v['hi']:.4g}"
        lines.append(f"| {k} | {rng} | {v['value']:.4g} | {'ok' if v['pass'] else 'FAIL'} |")
    return "\n".join(lines)


def compare(zc, folder, name, label):
    import ridges.c3ref as c3ref
    from ridges import pictures as pic
    pic.sheet_compare(zc, np.flipud(c3ref.load_c3()), folder, label)
    for ext in ("png", "jpg"):
        (Path(folder) / f"3_compare.{ext}").replace(Path(folder) / f"{name}.{ext}")


def defaults():
    return {n: d for _, n, d, _ in dial_list()}


def log(text):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(text + "\n")


def cmd_dials():
    rows = dial_list()
    log("# Tune log (card procgen-relief--tune)\n\nTags: cited = value or method from a source; C3 = rough value read off C3, not tuned; PH = placeholder, no source; none = untagged in source.\n\n"
        "## Tunable dials before iteration 1\n\n| file | dial | default | tag |\n|---|---|---|---|\n" + "\n".join(f"| {m} | {n} | {d} | {t} |" for m, n, d, t in rows) + "\n\n"
        "Not dials (not tuned): flatness 1 deg, geomorphon radii, notch and knob prominence, cliff threshold, lowland percentile (all in schema.py); forces stack dials (n_thrusts 1, dip 25 deg, thicknesses).\n")
    print(f"{len(rows)} dials")


def cmd_iter(note, over):
    TUNE.mkdir(parents=True, exist_ok=True)
    prev = json.loads(STATE.read_text()) if STATE.exists() else {"n": 0, "over": {}, "passing": None, "dist": None}
    n = prev["n"] + 1
    dflt = defaults()
    r, z0, zc, res, sec = run_seed(42, over)
    npass = sum(v["pass"] for v in res.values())
    dist = distance(res)
    compare(zc, TUNE, f"iter_{n:02d}_compare", f"Seed 42, iteration {n}")
    (TUNE / f"iter_{n:02d}_table.md").write_text(full_table(res) + "\n", encoding="utf-8")
    ch = {k: v for k, v in over.items() if prev["over"].get(k) != v}
    chtxt = "; ".join(f"{k}: tuned, not sourced: {dflt[k]} -> {v}" for k, v in ch.items()) or "none"
    verdict = "" if prev["passing"] is None else f" (previous: {prev['passing']} rows, distance {prev['dist']:.2f})"
    log(f"## Iteration {n}: {note}\n\n- Changed (this iteration): {chtxt}\n- Cumulative overrides: {json.dumps(over)}\n- Rows passing: {npass} of {len(res)}{verdict}; distance of failing rows to C3 (range widths): {dist:.2f}; run {sec:.0f} s\n"
        f"- Failing: {fmt_fail(res)}\n- Picture: tune/iter_{n:02d}_compare.jpg; table: tune/iter_{n:02d}_table.md\n")
    STATE.write_text(json.dumps({"n": n, "over": over, "passing": npass, "dist": dist}))
    print(f"iteration {n}: {npass}/{len(res)} pass, distance {dist:.2f}, {sec:.0f} s{verdict}")
    print(fmt_fail(res))


def cmd_final():
    out = TUNE / "final"
    out.mkdir(parents=True, exist_ok=True)
    allres, sec = {}, 0
    for s in gen.SEEDS:
        r, z0, zc, res, t = run_seed(s, {})
        sec += t
        allres[s] = res
        gen.write_png(zc, out / f"seed_{s}", r)
        np.save(out / f"seed_{s}" / "z_eroded.npy", zc.astype(np.float32))
        compare(zc, out, f"seed_{s}_compare", f"Seed {s}, tuned dials")
        print(f"Seed {s}: {sum(v['pass'] for v in res.values())}/{len(res)} pass, {t:.0f} s")
    names = [str(s) for s in gen.SEEDS]
    lines = ["| row | C3 range | " + " | ".join(f"Seed {n}" for n in names) + " |", "|---|---|" + "---|" * len(names)]
    for k, v in allres[42].items():
        rng = "none" if v["lo"] is None else f"{v['lo']:.4g} to {v['hi']:.4g}"
        lines.append(f"| {k} | {rng} | " + " | ".join(f"{allres[int(n)][k]['value']:.4g} {'ok' if allres[int(n)][k]['pass'] else 'FAIL'}" for n in names) + " |")
    lines.append("| rows passing | | " + " | ".join(f"{sum(v['pass'] for v in allres[int(n)].values())} of {len(allres[42])}" for n in names) + " |")
    (out / "table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    log("## Final: Seeds 42, 1337, 2026 with the final dials, unchanged\n\n" + "\n".join(lines) + "\n\nPictures: tune/final/seed_<n>_compare.jpg; 16-bit PNGs: tune/final/seed_<n>/heightfield.png\n")
    print("\n".join(lines))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "dials":
        cmd_dials()
    elif a[0] == "iter":
        cmd_iter(a[1], {k: (float(v) if "." in v or "e" in v.lower() else int(v)) for k, v in (x.split("=") for x in a[2:])})
    elif a[0] == "final":
        cmd_final()
