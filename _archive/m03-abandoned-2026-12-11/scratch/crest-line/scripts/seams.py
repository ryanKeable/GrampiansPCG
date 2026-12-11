"""Mark the E-W seams on a try's Seeds (diagnosis only; the generator is not changed).

Usage: python seams.py [tag]        (tag names the output, default try3; reads the current out/seed<N>.npz)
A seam is a row where the shading changes along y in step across a wide run of columns, west
or east of the crest. Score per row and side = mean of d(hillshade)/dy over that side's columns
(signed, so only an in-step change scores). A row is marked if it scores in the top 1.5 % and over 2.5x the side's median.
Writes out/seams_<tag>.png: plain hillshade, seams in yellow (west) and cyan (east),
summit row as a dotted magenta line.
"""
import json
import sys

import numpy as np
from PIL import Image, ImageDraw

from common import CELL, OUT, bm, hillshade

SEEDS = [42, 101, 202, 303]


def seams(hs, xc, min_gap=8):
    dy = np.gradient(hs, axis=0)
    cols = np.arange(hs.shape[1])[None, :]
    found = []
    for side, mask in (("west", cols < xc[:, None] - 8), ("east", cols > xc[:, None] + 20)):
        s = np.array([abs(dy[r][mask[r]].mean()) if mask[r].sum() > 30 else 0 for r in range(len(hs))])
        thr = max(2.5 * np.median(s[s > 0]), np.percentile(s, 98.5))
        rows = []
        for r in np.argsort(s)[::-1]:
            if s[r] < thr:
                break
            if all(abs(r - q) >= min_gap for q in rows):
                rows.append(int(r))
        found += [(side, r, float(s[r])) for r in rows]
    return found


def main(tag):
    W, k = 520, 520 / 200
    img = Image.new("RGB", (4 * W + 50, W + 60), "white")
    dr = ImageDraw.Draw(img)
    dr.text((10, 6), f"{tag} seams: yellow = west of the crest, cyan = east; dotted magenta = summit row. "
            "A seam = a row where the shading changes in step across the slope.", fill="black")
    log = {}
    for i, s in enumerate(SEEDS):
        d = np.load(OUT / f"seed{s}.npz")
        z20 = bm(d["z"])
        xc = d["xc"].reshape(200, 2).mean(1) / CELL - 0.5
        hs = hillshade(z20, CELL)
        info = json.loads((OUT / f"seed{s}.json").read_text())
        rs = int(round((4000 - info["summit_y"]) / CELL - 0.5))
        im = Image.fromarray((hs * 255).astype(np.uint8)).resize((W, W), Image.BILINEAR).convert("RGB")
        dd = ImageDraw.Draw(im)
        for x in range(0, W, 12):
            dd.line([(x, (rs + .5) * k), (x + 5, (rs + .5) * k)], fill=(220, 0, 220), width=2)
        found = seams(hs, xc)
        for side, r, sc in found:
            y = (r + .5) * k
            x0, x1 = (0, (xc[r] - 8) * k) if side == "west" else ((xc[r] + 20) * k, W)
            dd.line([(x0, y), (x1, y)], fill=(255, 220, 0) if side == "west" else (0, 230, 255), width=3)
            dd.text((x0 + 4 if side == "west" else x1 - 60, y - 14), f"y {4000 - (r + .5) * CELL:.0f}",
                    fill=(0, 0, 0))
        ox = 10 + i * (W + 10)
        img.paste(im, (ox, 45))
        dr.text((ox, 28), f"Seed {s}  (summit y {info['summit_y']:.0f} m)", fill="black")
        log[s] = [{"side": a, "y_m": round(4000 - (r + .5) * CELL), "score": round(b, 4)} for a, r, b in found]
    img.save(OUT / f"seams_{tag}.png")
    print(json.dumps(log, indent=0))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "try3")
