"""One named variant run: python -m relief.run NAME [--seeds 42 ...] [dial=value ...] [CONST=value ...].
Overrides are per process, so a variant is a command line, not an edited macro.py. Output: data/relief_out/NAME/ (bundles, validation,
visual audit, contours_vs_c3.png, run.json with the recipe, overrides and provenance)."""
import argparse
import ast
import json
import sys
import time
from dataclasses import asdict, fields, replace

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource

from relief import grampians_check as gc, generator, macro, measures, visual_audit

OUT = generator.TOOLS / "data" / "relief_out"


def f0(v, w=0):
    """A measure for print: None (no crest, review F7) shows as 'none'."""
    return f"{'none':>{w}}" if v is None else f"{v:{w}.0f}"


def parse(items):
    """['dip_deg=30', 'FLANK_EASE_MIN=1.0'] -> (dials, consts). Quilt is frozen, so its constants are refused."""
    from relief import quilt
    dial_names = {f.name for f in fields(macro.GrampiansRecipe)}
    dials, consts = {}, {}
    for item in items:
        k, sep, v = item.partition("=")
        if not sep:
            raise SystemExit(f"expected name=value, got {item!r}")
        val = ast.literal_eval(v)
        if k.isupper():
            if hasattr(quilt, k):   # also MACRO_SIGMA_M: macro and quilt must split at the same sigma (review F2)
                raise SystemExit(f"{k} is a quilt constant; quilt is frozen")
            if not (hasattr(macro, k) or hasattr(generator, k)):
                raise SystemExit(f"unknown constant {k} (not in macro or generator)")
            consts[k] = val
        elif k == "seed":
            raise SystemExit("use --seeds, not seed=")
        elif k in dial_names:
            dials[k] = val
        else:
            raise SystemExit(f"unknown dial {k}")
    return dials, consts


def apply(dials, consts):
    for k, v in consts.items():
        setattr(macro if hasattr(macro, k) else generator, k, v)   # macro wins: generator.py's same-named round-3 constants are dead (review F5)
    return replace(macro.GrampiansRecipe(), **dials)


def picture(path, name, grids):
    """grids: [(label, c3 grid, seed grid, west_minus_east string)] at 20 m, north-up. One shared colour range, 25 m contours (100 m heavier)."""
    z0 = min(float(np.min(g)) for _, a, b, _ in grids for g in (a, b))
    z1 = max(float(np.max(g)) for _, a, b, _ in grids for g in (a, b))
    lv = np.arange(np.floor(z0 / 25) * 25, z1 + 25, 25)
    fig, ax = plt.subplots(len(grids), 2, figsize=(14, 7.2 * len(grids)), squeeze=False)
    for i, (label, c3, sd, wme) in enumerate(grids):
        for j, (g, t) in enumerate(((c3, "C3"), (sd, label))):
            a = ax[i, j]
            a.imshow(LightSource(315, 45).shade(g, plt.cm.terrain, vmin=z0, vmax=z1, vert_exag=2, dx=20, dy=20), extent=(0, 4, 0, 4))
            ys = np.linspace(4, 0, g.shape[0])
            xs = np.linspace(0, 4, g.shape[1])
            a.contour(xs, ys, g, lv, colors="k", linewidths=[1.0 if l % 100 == 0 else 0.3 for l in lv])
            a.set_title(t if j == 0 else f"{name} {label}: west-east {wme}", fontsize=9)
            a.set_xlabel("km")
    fig.tight_layout()
    fig.savefig(path, dpi=100)  # 14 in x 100 dpi = 1400 px wide
    plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--seeds", type=int, nargs="+", default=[42])
    ap.add_argument("overrides", nargs="*")
    a = ap.parse_args(argv)
    dials, consts = parse(a.overrides)
    r0 = apply(dials, consts)
    folder, wall = OUT / a.name, {}
    sheet = gc.sheet
    if len(a.seeds) < 2:  # grampians_check.sheet builds three histogram panels and needs two Seeds; the one-Seed sheet is skipped, the rest of validate still runs
        gc.sheet = lambda *x: None
    t = time.time()
    try:
        generator.main(tuple(a.seeds), r0, out=folder)
    finally:
        gc.sheet = sheet   # restored, so later runs in this process still draw it (review F4)
    wall["generate_and_validate"] = round(time.time() - t, 1)
    t = time.time()
    visual_audit.main([str(folder)])
    wall["visual_audit"] = round(time.time() - t, 1)
    t = time.time()
    c3 = visual_audit.windows20(("C3",))["C3"]
    sk = {"C3": measures.skeleton(c3)}
    grids = []
    for s in a.seeds:
        g = measures.seed_grid(folder, s)
        sk[str(s)] = measures.skeleton(g)
        grids.append((f"seed {s}", c3, g, " / ".join(f0(sk[str(s)][th]['west_minus_east_m']) for th in measures.THIRDS)))
    picture(folder / "contours_vs_c3.png", a.name, grids)
    wall["measures_picture"] = round(time.time() - t, 1)
    print(f"{'third':8}{'crest C3':>10}{'crest':>8}{'W-E C3':>9}{'W-E':>8}   seeds {a.seeds}")
    for s in a.seeds:
        for th in measures.THIRDS:
            print(f"{th:8}{f0(sk['C3'][th]['crest_height_m'], 10)}{f0(sk[str(s)][th]['crest_height_m'], 8)}"
                  f"{f0(sk['C3'][th]['west_minus_east_m'], 9)}{f0(sk[str(s)][th]['west_minus_east_m'], 8)}   seed {s}")
    (folder / "run.json").write_text(json.dumps({
        "argv": sys.argv[1:] if argv is None else list(argv), "seeds": a.seeds, "dials": dials, "constants": consts,
        "recipe": asdict(r0), "provenance": generator.provenance(), "skeleton": sk, "wall_s": wall}, indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
