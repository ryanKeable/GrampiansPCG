"""Batch runner: score several recipe variants in one process and draw ONE contact sheet (C3 first, then each variant:
hillshade, stacked E-W sections, stacked N-S sections). Faster cycle for the generate-check loop (handoff m03-procgen-relief-2, step 3).
  python -m relief.batch NAME [--preview] [--seeds 42,1337] "label:dial=v,dial=v" "label2:..."
A variant with no dials ("base:") uses the file defaults. Dials are Recipe (generator.py) or erosion Dials fields, found by name.
--preview: generator and erosion run at 40 m (about 4 x fewer cells), the result is resampled to 20 m and scored on the directional rows only.
Without it: 20 m, full schema. Eroded fields are cached on disk by a hash of (cell, recipe, dials), so a re-run only re-scores and re-draws.
Writes Tools/data/relief_out/batch/NAME/: sheet.png and sheet.jpg (480 px wide, under 60 KB), table.md. Run from Tools/ with .venv/Scripts/python.exe.
"""
import hashlib
import json
import sys
import time
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy import ndimage

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from . import erosion as ero  # noqa: E402
from . import legacy_generator as gen  # noqa: E402
from . import schema  # noqa: E402
from .tune import split  # noqa: E402

OUT = TOOLS / "data" / "relief_out" / "batch"
CACHE = TOOLS / "data" / "relief_out" / "cache"
PREVIEW_CELL = 40.0
ROWS = (10, 50, 90, 130, 170)     # E-W sections, north at top (row 0 = north)
COLS = (20, 70, 120, 170)         # N-S sections, west at bottom


@contextmanager
def cell_size(cell):
    """shortcut: swaps the cell-size constants of generator and erosion for the preview; not thread-safe. Upgrade: pass the cell
    through Recipe when the base is rebuilt (step 4)."""
    old = gen.CELL, gen.CORE, ero.CELL, ero.DIST
    gen.CELL = ero.CELL = cell
    gen.CORE = round(4000 / cell) + 1
    ero.DIST = np.array([cell * np.hypot(a, b) for a, b in ero.DIRS])
    try:
        yield
    finally:
        gen.CELL, gen.CORE, ero.CELL, ero.DIST = old


def field(seed, over, preview):
    """North-up 200 x 200 field at 20 m (generator + erosion), from the disk cache when this exact recipe was run before."""
    og, oe = split(over)
    r, d = gen.Recipe(seed=seed, **og), replace(ero.Dials(), **oe)
    cell = PREVIEW_CELL if preview else gen.CELL
    key = hashlib.sha1(repr((cell, r, d)).encode()).hexdigest()[:16]
    f = CACHE / f"{key}.npy"
    if f.exists():
        return np.load(f), True
    with cell_size(cell):
        z, _ = ero.run(r, d, "all", z=gen.generate(r))
        zc = gen.crop(r, z, gen.CORE)
    if preview:
        zc = ndimage.zoom(zc, 201 / zc.shape[0], order=1)  # 101 nodes at 40 m to 201 at 20 m (same 4 km)
    assert zc.shape == (201, 201), zc.shape
    z20 = np.flipud(zc)[:200, :200]
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(f, z20.astype(np.float32))
    return z20, False


def sheet(fields, scores, folder, title):
    """One row per field: hillshade (sun NW, same scale), stacked E-W sections, stacked N-S sections."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ridges import pictures as pic
    n = len(fields)
    h = 1.45 * n + 0.45
    fig, ax = plt.subplots(n, 3, figsize=(4.8, h), gridspec_kw=dict(width_ratios=[1, 1.25, 1.25]))
    ax = np.atleast_2d(ax)
    fig.subplots_adjust(left=0.02, right=0.99, bottom=0.02, top=1 - 0.45 / h, wspace=0.08, hspace=0.25)
    fig.suptitle(title, fontsize=6.5, x=0.02, y=1 - 0.08 / h, ha="left", va="top")
    x = np.arange(200) * 20
    for i, (name, z) in enumerate(fields.items()):
        ax[i, 0].imshow(pic.hillshade(np.flipud(z)), origin="lower", cmap="gray", vmin=0, vmax=1, extent=[0, 4000, 0, 4000])
        ax[i, 0].set_title(f"{name} {scores.get(name, '')}", fontsize=5.5, loc="left", pad=1.5)
        for k, r in enumerate(ROWS):
            ax[i, 1].plot(x, z[r] + (len(ROWS) - 1 - k) * 150, lw=0.5)
        ax[i, 1].set_title("E-W sections, north at top", fontsize=5, loc="left", pad=1.5)
        for k, c in enumerate(COLS):
            ax[i, 2].plot(x, z[::-1, c] + k * 150, lw=0.5)
        ax[i, 2].set_title("N-S sections, south left, west at bottom", fontsize=5, loc="left", pad=1.5)
        ax[i, 1].set_ylim(200, 1550)
        ax[i, 2].set_ylim(200, 1400)
        for a in ax[i]:
            a.set_xticks([]); a.set_yticks([])
    return pic._save(fig, folder, "sheet")


def run(name, variants, seeds=(42,), preview=False):
    from ridges.c3ref import load_c3
    folder = OUT / name
    folder.mkdir(parents=True, exist_ok=True)
    score = schema.check_directional if preview else schema.check
    c3 = load_c3()
    fields, res, notes = {"C3": c3}, {"C3": score(c3)}, []
    for label, over in variants.items():
        for s in seeds:
            t = time.time()
            z, cached = field(s, over, preview)
            k = f"{label} s{s}"
            fields[k], res[k] = z, score(z)
            notes.append(f"{k}: {time.time() - t:.1f} s{' (cached)' if cached else ''}")
    tags = {k: f"({sum(v['pass'] for v in r.values())}/{len(r)} rows)" for k, r in res.items()}
    kind = "preview 40 m, directional rows" if preview else "20 m, full schema"
    jpg = sheet(fields, tags, folder, f"Batch {name}: {kind}. Hillshade sun NW, 4 x 4 km, north up")
    names = list(res)
    lines = [f"# Batch {name} ({kind})", "", "Variants: " + json.dumps(variants), "", "| row | C3 range | " + " | ".join(names) + " |",
             "|---|---|" + "---|" * len(names)]
    for row, v in res["C3"].items():
        lines.append(f"| {row} | {v['lo']:.4g} to {v['hi']:.4g} | " + " | ".join(
            f"{res[n][row]['value']:.4g}{'' if res[n][row]['pass'] else ' X'}" for n in names) + " |" if v["lo"] is not None else
            f"| {row} | none | " + " | ".join(f"{res[n][row]['value']:.4g}" for n in names) + " |")
    lines += ["", "X = outside C3's range. " + "; ".join(notes), f"Picture: {jpg.name} (PNG beside it)."]
    (folder / "table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(notes))
    print({k: v for k, v in tags.items()})
    print("wrote", jpg)
    return res, jpg


def _parse(args):
    pv, seeds, rest = "--preview" in args, (42,), []
    it = iter(a for a in args if a != "--preview")
    for a in it:
        if a == "--seeds":
            seeds = tuple(int(s) for s in next(it).split(","))
        else:
            rest.append(a)
    name, variants = rest[0], {}
    for v in rest[1:]:
        label, _, dials = v.partition(":")
        variants[label] = {k: (float(x) if "." in x or "e" in x.lower() else int(x)) for k, x in (p.split("=") for p in dials.split(",") if p)}
    return name, variants, seeds, pv


if __name__ == "__main__":
    name, variants, seeds, pv = _parse(sys.argv[1:])
    run(name, variants, seeds, pv)
