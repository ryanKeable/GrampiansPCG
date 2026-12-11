"""Pictures for the author: four Seeds beside C3 and C5, 20 m block mean, plain and highlighted;
crest height along the line; and, per Seed, the real 4 km stretch of the ridge whose peak and
saddle layout is closest (the neighbour crop that backs it).

Usage: python sheet.py <tag>        (run measure.py and crest.py first)
Writes out/<tag>_plain.png, out/<tag>_highlight.png, out/<tag>_along.png, out/<tag>_backing.png,
out/<tag>_numbers.json. Highlights: red line = crest; red dots = peaks, blue = saddles, found by
04's step 4c detector on each picture's own heights (prominence >= 20 m).
"""
import hashlib
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import CELL, CELLS, GAP_M, OUT, bm, crest_extremes, hillshade, strip_crest, strip_z

SEEDS = [42, 101, 202, 303]


def stamp():
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    h = hashlib.sha256()
    for s in SEEDS:
        h.update((OUT / f"seed{s}.npz").read_bytes())
    return f"base {rev}; seeds hash {h.hexdigest()[:10]}; 20 m block mean, light NW 45 deg"


def panels():
    """name -> (z20 200x200, crest col per row (20 m), kept extreme rows, detrended, crest height)."""
    z = strip_z()
    cf = strip_crest(z)
    ch, keep, det = crest_extremes(z, cf)
    P = {}
    for name, (r0, c0) in CELLS.items():
        rows = slice(r0, r0 + 200)
        P[name] = (z[rows, c0:c0 + 200], cf[rows] - c0, [k - r0 for k in keep if r0 <= k < r0 + 200],
                   det[rows], ch[rows])
    for s in SEEDS:
        d = np.load(OUT / f"seed{s}.npz")
        z20 = bm(d["z"])
        xc20 = d["xc"].reshape(200, 2).mean(1) / CELL - 0.5
        ch_s, keep_s, det_s = crest_extremes(z20, xc20)
        P[f"Seed {s}"] = (z20, xc20, keep_s, det_s, ch_s)
    return P, (z, cf, ch, det)


def sheet(P, tag, hl, st):
    names = list(P)
    W = 560
    img = Image.new("RGB", (3 * W + 40, 2 * (W + 30) + 50), "white")
    dr = ImageDraw.Draw(img)
    dr.text((10, 8), f"{'Highlighted' if hl else 'Plain'}: C3 and C5 (real) beside Seeds 42, 101, 202, 303 (crest layer only). {st}", fill="black")
    for i, n in enumerate(names):
        z20, xc, keep, det, _ = P[n]
        hs = (hillshade(z20, CELL) * 255).astype(np.uint8)
        im = Image.fromarray(hs).resize((W, W), Image.BILINEAR).convert("RGB")
        d = ImageDraw.Draw(im)
        if hl:
            k = W / 200
            pts = [((xc[r] + 0.5) * k, (r + 0.5) * k) for r in range(200)]
            d.line(pts, fill=(220, 30, 30), width=2)
            for r in keep:
                cx, cy = (xc[r] + 0.5) * k, (r + 0.5) * k
                col = (220, 30, 30) if det[r] > 0 else (30, 60, 230)
                d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=col, outline="white")
        ox, oy = 10 + (i % 3) * (W + 10), 40 + (i // 3) * (W + 30)
        img.paste(im, (ox, oy + 18))
        dr.text((ox, oy + 2), f"{n}   (4 x 4 km, north up)", fill="black")
    img.save(OUT / f"{tag}_{'highlight' if hl else 'plain'}.png")


def along(P, tag, st):
    fig, ax = plt.subplots(figsize=(11, 4.6))
    y = 4000 - (np.arange(200) + 0.5) * CELL
    for n, (_, _, keep, det, ch) in P.items():
        lw = 2.4 if n in CELLS else 1.3
        ls = "-" if n in CELLS else "--"
        line, = ax.plot(y, ch, ls, lw=lw, label=n)
        ax.plot(y[keep], ch[keep], "o", color=line.get_color(), ms=4)
    ax.set_xlabel("metres north of the Patch's south edge"); ax.set_ylabel("crest height (m)")
    ax.set_title("Crest height along the line; dots = peaks and saddles (04 step 4c)\n" + st, fontsize=9)
    ax.legend(ncol=6, fontsize=8); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig(OUT / f"{tag}_along.png", dpi=90); plt.close(fig)


def backing(P, strip, tag, st):
    z, cf, ch, det = strip
    nr = z.shape[0]
    ynorth = (nr - np.arange(nr)) * CELL - CELL / 2
    gap = np.where((ynorth >= GAP_M[0]) & (ynorth <= GAP_M[1]))[0]
    starts = [s for s in range(0, nr - 200 + 1) if not (s <= gap.max() and s + 200 > gap.min())]
    res = {}
    fig, axs = plt.subplots(len(SEEDS), 2, figsize=(11, 4 * len(SEEDS)),
                            gridspec_kw={"width_ratios": [1.6, 1]})
    mid = slice(20, 180)
    for i, s in enumerate(SEEDS):
        _, _, _, det_s, ch_s = P[f"Seed {s}"]
        best = max(starts, key=lambda q: np.corrcoef(det_s[mid], det[q:q + 200][mid])[0, 1])
        r = float(np.corrcoef(det_s[mid], det[best:best + 200][mid])[0, 1])
        y0 = float(ynorth[best + 199] - CELL / 2)
        where = ("C3" if abs(best - CELLS["C3"][0]) < 50 else "C5" if abs(best - CELLS["C5"][0]) < 50
                 else "neighbour")
        res[s] = {"best_window_m_north_of_strip_south": [round(y0), round(y0 + 4000)], "r": round(r, 2),
                  "where": where}
        yy = 4000 - (np.arange(200) + 0.5) * CELL
        ax = axs[i, 0]
        ax.plot(yy, det_s, "k-", lw=1.6, label=f"Seed {s}")
        ax.plot(yy, det[best:best + 200], "g-", lw=1.4,
                label=f"real ridge {y0 / 1000:.1f}-{(y0 + 4000) / 1000:.1f} km ({where})")
        ax.set_title(f"Seed {s}: crest height minus its 2 km mean, against the closest real stretch (r = {r:.2f})", fontsize=9)
        ax.legend(fontsize=8); ax.grid(alpha=.3); ax.set_xlabel("m north")
        c0 = int(np.clip(np.median(cf[best:best + 200]) - 100, 0, z.shape[1] - 200))
        g = z[best:best + 200, c0:c0 + 200]
        kp = [k for k in crest_extremes(z, cf)[1] if best <= k < best + 200]
        axs[i, 1].imshow(hillshade(g, CELL), cmap="gray", vmin=0, vmax=1, extent=[0, 4000, 0, 4000])
        rows = np.arange(best, best + 200)
        axs[i, 1].plot((cf[rows] - c0 + 0.5) * CELL, 4000 - (rows - best + 0.5) * CELL, "r-", lw=1)
        for k in kp:
            axs[i, 1].plot((cf[k] - c0 + 0.5) * CELL, 4000 - (k - best + 0.5) * CELL, "o",
                           color="red" if det[k] > 0 else "blue", ms=5)
        axs[i, 1].set_title(f"the real stretch, 20 m ({where})", fontsize=9)
        axs[i, 1].set_xticks([]); axs[i, 1].set_yticks([])
    fig.suptitle(st, fontsize=8)
    fig.tight_layout(); fig.savefig(OUT / f"{tag}_backing.png", dpi=80); plt.close(fig)
    return res


def main(tag):
    st = stamp()
    P, strip = panels()
    sheet(P, tag, False, st)
    sheet(P, tag, True, st)
    along(P, tag, st)
    res = {"stamp": st, "backing": backing(P, strip, tag, st), "panels": {}}
    for n, (_, _, keep, det, ch) in P.items():
        pk = [r for r in keep if det[r] > 0]
        y = 4000 - (np.array(keep) + 0.5) * CELL
        res["panels"][n] = {"peaks": len(pk), "saddles": len(keep) - len(pk),
                            "summit_y": round(4000 - (int(np.argmax(ch)) + 0.5) * CELL),
                            "summit_z": round(float(ch.max())),
                            "extremes_y_z": [[round(a), round(float(ch[r]))] for a, r in zip(y, keep)]}
    (OUT / f"{tag}_numbers.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res["backing"]))
    for n, v in res["panels"].items():
        print(n, v["peaks"], "peaks", v["saddles"], "saddles; summit", v["summit_y"], v["summit_z"])


if __name__ == "__main__":
    main(sys.argv[1])
