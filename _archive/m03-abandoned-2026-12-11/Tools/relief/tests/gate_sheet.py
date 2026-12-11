"""Visual-gate picture: plain hillshade of C3 next to generated Seeds (VALIDATION.md section 3).

python -m relief.tests.gate_sheet RUN_FOLDER --seeds 42 101 202 [--box x0 y0 x1 y1] [--px 500]
       [--hold 303] --out PATH.jpg
Box is in Patch metres from the SW corner. --hold writes <out stem>_holdout.jpg (C3 + held Seeds).
"""
import argparse
from pathlib import Path
import numpy as np
from matplotlib.colors import LightSource
from PIL import Image, ImageDraw

from relief import measures, visual_audit as va

N, CELL, PATCH_M = 200, 20, 4000


def sheet(grids, box, px, out):
    ls = LightSource(315, 45)
    if box:
        x0, y0, x1, y1 = box
        r0, r1, c0, c1 = (PATCH_M - y1) // CELL, (PATCH_M - y0) // CELL, x0 // CELL, x1 // CELL
    else:
        r0, r1, c0, c1 = 0, N, 0, N
    tiles = []
    for name, z in grids:
        h = ls.hillshade(z, vert_exag=2, dx=CELL, dy=CELL)[r0:r1, c0:c1]  # shade whole grid, then crop
        im = Image.fromarray((h * 255).astype(np.uint8)).resize((px, max(1, px * (r1 - r0) // (c1 - c0))))
        ImageDraw.Draw(im).text((4, 4), name, fill=255)
        tiles.append(im)
    cols = len(tiles) if len(tiles) <= 3 else 2
    rows = -(-len(tiles) // cols)
    w, h = tiles[0].size
    o = Image.new("L", (cols * w + (cols - 1) * 4, rows * h + (rows - 1) * 4), 255)
    for i, t in enumerate(tiles):
        o.paste(t, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    o.save(out, quality=85)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("run")
    a.add_argument("--seeds", type=int, nargs="+", default=[42, 101, 202])
    a.add_argument("--hold", type=int, nargs="*", default=[])
    a.add_argument("--box", type=int, nargs=4)
    a.add_argument("--px", type=int, default=500)
    a.add_argument("--out", required=True)
    a = a.parse_args()
    run = Path(a.run)
    if not run.is_dir():
        raise SystemExit(f"run folder not found: {run}")
    c3 = ("C3", va.windows20(("C3",))["C3"])

    def grids(seeds):
        out = [c3]
        for s in seeds:
            try:
                out.append((str(s), measures.seed_grid(run, s)))
            except Exception as e:  # missing Seed folder must be loud
                raise SystemExit(f"Seed {s}: cannot load from {run}: {e}")
        return out

    sheet(grids(a.seeds), a.box, a.px, a.out)
    if a.hold:
        o = Path(a.out)
        sheet(grids(a.hold), a.box, a.px, o.with_name(o.stem + "_holdout.jpg"))


if __name__ == "__main__":
    main()
