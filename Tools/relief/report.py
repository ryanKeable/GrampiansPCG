"""Process report pictures and table (handoff m03-procgen-relief-3, step 4): the base steps, then the erosion steps, for Seed 42 only (author 2026-11-20; gen.SEEDS).
Writes Tools/data/relief_out/report/: base_steps, erosion_steps (Seed 42), finals (all Seeds), section_before and section_after (rock coloured,
Seed 42), each a JPEG (480 px, under 60 KB) with a PNG beside it; table.md and table.json (full schema per Seed, before and after erosion).
Run from Tools/: .venv/Scripts/python.exe -m relief.report   (about 1.5 min)
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from . import batch, schema  # noqa: E402
from . import erosion as ero  # noqa: E402
from . import legacy_generator as gen  # noqa: E402

OUT = TOOLS / "data" / "relief_out" / "report"
BASE_LABELS = {"ramp": "1 ramp", "bend": "2 bend, wander", "fall": "3 fall, wobble", "round": "4 rounded", "zones": "5 zones",
               "detail": "6 detail, warp"}
ERO_LABELS = {0.25: "7 erosion 25%", 0.5: "8 erosion 50%", 0.75: "9 erosion 75%", "before gullies": "10 erosion 100%", 1.0: "11 gullies, meanders"}


def north_up(r, z):
    return np.flipud(gen.crop(r, z))[:200, :200]


def _tags(fields):
    return {k: f"({sum(v['pass'] for v in schema.check(z).values())}/{len(schema.check(z))})" for k, z in fields.items() if k != "C3"}


def sheet_lowering(r, z0, z, folder):
    """Picture: where erosion lowered the ground (left) and drainage area at the end (right), padded grid with the Patch boxed, inflow cells marked."""
    import matplotlib.pyplot as plt
    from ridges import pictures as pic
    d = ero.Dials()
    src = ero.inflow(r, z0, d)
    don, rec, w, _ = ero.routing(ero.fill(z, d.fill_eps_m), d.flow_exp)
    area = ero.drainage_area(ero.fill(z, d.fill_eps_m), don, rec, w, src)
    m = r.margin_m
    ext = [-m, 4000 + m, -m, 4000 + m]
    fig, ax = plt.subplots(1, 2, figsize=(4.8, 2.7))
    fig.subplots_adjust(left=0.07, right=0.93, bottom=0.08, top=0.84, wspace=0.35)
    fig.suptitle(f"Seed {r.seed}: where erosion cut, and where the water went (6 x 6 km with margin; dashed box = the Patch)", fontsize=6, x=0.02, ha="left")
    low = z0 - z
    im = ax[0].imshow(low, origin="lower", extent=ext, cmap="magma_r", vmin=0, vmax=float(np.percentile(low, 99.5)))
    ax[0].set_title("ground lowered (m)", fontsize=6, loc="left", pad=2)
    fig.colorbar(im, ax=ax[0], fraction=0.046, pad=0.02).ax.tick_params(labelsize=5)
    im = ax[1].imshow(np.log10(area / 1e6), origin="lower", extent=ext, cmap="Blues", vmin=-2, vmax=1.5)
    ax[1].set_title("drainage area, log10 km2", fontsize=6, loc="left", pad=2)
    fig.colorbar(im, ax=ax[1], fraction=0.046, pad=0.02).ax.tick_params(labelsize=5)
    jj, ii = np.nonzero(src)
    for a in ax:
        a.plot([0, 4000, 4000, 0, 0], [0, 0, 4000, 4000, 0], "--", color="k", lw=0.6)
        a.scatter((ii - m / gen.CELL) * gen.CELL, (jj - m / gen.CELL) * gen.CELL, s=3, color="#1f77b4" if a is ax[0] else "#d62728", label="inflow cells")
        a.tick_params(labelsize=5, length=2, pad=1)
    ax[0].legend(fontsize=5, frameon=False, loc="lower left")
    core = gen.crop(r, low)
    print(f"lowering in the Patch: median {np.median(core):.2f} m, p99 {np.percentile(core, 99):.1f} m, max {core.max():.1f} m; "
          f"area max {area.max() / 1e6:.1f} km2 at col {np.unravel_index(area.argmax(), area.shape)}")
    return pic._save(fig, folder, "lowering")


def main():
    from ridges.c3ref import load_c3
    OUT.mkdir(parents=True, exist_ok=True)
    c3 = load_c3()
    res, finals, info = {}, {"C3": c3}, {}
    for s in gen.SEEDS:
        r = gen.Recipe(seed=s)
        st, fr = {}, {}
        t = time.time()
        z0 = gen.generate(r, st)
        z, info[s] = ero.run(r, ero.Dials(), "all", z=z0, frames=fr)
        info[s]["seconds"] = round(time.time() - t, 1)
        print(f"Seed {s}: {info[s]}")
        res[f"{s} before"] = schema.check(np.flipud(gen.crop(r, z0)))
        res[f"{s} after"] = schema.check(np.flipud(gen.crop(r, z)))
        finals[f"Seed {s} final"] = north_up(r, z)
        gen.write_png(gen.crop(r, z), OUT / f"seed_{s}", r)
        if s == 42:
            base = {"C3": c3, **{BASE_LABELS[k]: north_up(r, v) for k, v in st.items()}}
            batch.sheet(base, _tags(base), OUT, "Seed 42 base steps 1-6, before erosion. Hillshade sun NW, 4 x 4 km, north up").replace(OUT / "base_steps.jpg")
            (OUT / "sheet.png").replace(OUT / "base_steps.png")
            steps = {"C3": c3, **{ERO_LABELS[k]: north_up(r, fr[k]) for k in ERO_LABELS}}
            batch.sheet(steps, _tags(steps), OUT, "Seed 42 erosion steps 7-11. Hillshade sun NW, 4 x 4 km, north up").replace(OUT / "erosion_steps.jpg")
            (OUT / "sheet.png").replace(OUT / "erosion_steps.png")
            sheet_lowering(r, z0, z, OUT)
            for name, zz, lab in (("section_before", z0, "before erosion"), ("section_after", z, "after erosion")):
                gen.sheet_section(r, gen.crop(r, zz), OUT, lab).replace(OUT / f"{name}.jpg")
                (OUT / "1_section.png").replace(OUT / f"{name}.png")
    batch.sheet(finals, _tags(finals), OUT, "Final field, Seed 42, beside C3. Hillshade sun NW, 4 x 4 km, north up").replace(OUT / "finals.jpg")
    (OUT / "sheet.png").replace(OUT / "finals.png")
    (OUT / "table.md").write_text(ero._table(res) + "\n", encoding="utf-8")
    (OUT / "table.json").write_text(json.dumps({"info": {str(k): v for k, v in info.items()},
                                                "rows": {n: {k: {"value": float(v["value"]), "pass": bool(v["pass"])} for k, v in rs.items()} for n, rs in res.items()}},
                                               indent=1), encoding="utf-8")
    print({n: sum(v["pass"] for v in rs.values()) for n, rs in res.items()}, "rows passing of", len(res["42 before"]))
    for p in sorted(OUT.glob("*.jpg")):
        print(p.name, p.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
