"""Fault finder: where and how an output differs from C3, found without the author naming it (author, 2026-11-23).
Both fields share C3's frame (the relief route draws on C3's crest), so they are compared place by place:
- Zones laid out from each field's own cliff top (dip slope, cliff top, face, apron, lowland, far east) x 16 bands of 250 m
  along the ridge (review, 2026-11-23); per cell: height, relief, slope, steep and flat share, facing (slope-weighted
  aspect), fine roughness (20-80 m), knobs and hollows (80-300 m), and hollow share (concave ground).
- A cell is flagged when out - C3 is more than LIMIT x C3's own spread inside that zone (floored, see FLOOR;
  facing: more than 45 deg off). Neighbouring flagged bands with the same zone, measure and sign merge into one fault.
- Plus crest-line faults (offset, fading). The first method, 500 m tiles, stays as find_tiles for comparison.
- Plus a whole-window aspect rose (which way the ground faces, weighted by slope).
Faults are ranked by size (sum of excess over the limit) and drawn on the output next to C3.
    Tools/.venv/Scripts/python.exe -m gen.faults            # relief step 5 (Seed 42) against C3
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage as ndi

from gen import common as cm

N, CELL, T = cm.N20, cm.CELL20, 25          # 25 cells = 500 m tiles, 8 x 8
NT = N // T
LIMIT = 1.5
# measure: (plain name, unit, word if out is higher, word if lower)
WORDS = {
    "height": ("ground height", "m", "too high", "too low"),
    "relief": ("relief (p90-p10)", "m", "too much relief", "too flat"),
    "slope": ("median slope", "deg", "too steep", "too gentle"),
    "steep": ("cliff share > 30 deg", "%", "too much cliff", "cliff missing"),
    "flat": ("flat share < 3 deg", "%", "too much flat", "flat missing"),
    "facing": ("facing direction", "deg", "turned clockwise", "turned anticlockwise"),
    "rough": ("fine roughness 20-80 m", "m", "too rough", "too smooth"),
    "hollow": ("hollow share (concave)", "%", "too hollow", "not hollowed enough"),
}


def slope_aspect(z):
    gy, gx = np.gradient(z, CELL)                 # north-up: gy = change going south
    s = np.degrees(np.arctan(np.hypot(gx, gy)))
    asp = np.degrees(np.arctan2(-gx, gy)) % 360   # direction the ground faces (downhill), 0 = north, 90 = east
    return s, asp


def tile_stats(z):
    s, asp = slope_aspect(z)
    rough = z - ndi.gaussian_filter(z, 2)
    hollow = ndi.laplace(ndi.gaussian_filter(z, 3)) > 0
    out = {k: np.zeros((NT, NT)) for k in WORDS}
    for i in range(NT):
        for j in range(NT):
            sl = np.s_[i * T:(i + 1) * T, j * T:(j + 1) * T]
            zt, st, at = z[sl], s[sl], np.radians(asp[sl])
            out["height"][i, j] = zt.mean() - z.mean()
            out["relief"][i, j] = np.percentile(zt, 90) - np.percentile(zt, 10)
            out["slope"][i, j] = np.median(st)
            out["steep"][i, j] = 100 * (st > 30).mean()
            out["flat"][i, j] = 100 * (st < 3).mean()
            out["facing"][i, j] = np.degrees(np.arctan2((st * np.sin(at)).sum(), (st * np.cos(at)).sum())) % 360
            out["rough"][i, j] = rough[sl].std()
            out["hollow"][i, j] = 100 * hollow[sl].mean()
    return out


def rose(z, n=8):
    s, asp = slope_aspect(z)
    b = ((asp + 180 / n) // (360 / n)).astype(int) % n
    w = np.bincount(b.ravel(), weights=s.ravel(), minlength=n)
    return 100 * w / w.sum()


# Zones laid out from each field's own cliff top (fault-finder reviews 1 and 2, 2026-11-23): signed distance east of it, row by row.
# The highest point was the first anchor; on C3's north end it sits on a broad top 600 m west of the cliff, which made fake faults.
# Names follow C3's layout; the bands are fixed distances, so "lowland" etc. are approximate. Bands along the ridge are 250 m.
ZONES = [("dip slope", -9e9, -100), ("cliff top", -100, 100), ("face", 100, 400), ("apron", 400, 1000),
         ("lowland", 1000, 2000), ("far east", 2000, 9e9)]
NB = 16
FLOOR = {"%": 5.0, "m": 20.0, "deg": 3.0}      # relief, rough, mid: also at least 20 % of C3's median in the zone (review 2)
LATER = {("flat", "apron"), ("flat", "lowland"), ("flat", "far east"), ("hollow", "apron"),
         ("rough", "apron"), ("mid", "apron"), ("rough", "lowland"), ("mid", "lowland"), ("hollow", "lowland")}  # gullies, debris (review 3)   # left to the erosion stage by the author


def cliff_top(z):
    """Per row, the top of the main east-facing face: the steepest east-facing cell from 200 m west to 1.2 km east of the
    crest, walked west while the ground stays over 20 deg; then a 180 m running median along the ridge."""
    from relief import forms
    gx = np.gradient(ndi.gaussian_filter(z, 1), CELL, axis=1)
    east = np.degrees(np.arctan(-np.minimum(gx, 0)))              # steepness of ground falling to the east
    crest = forms.marks(z)["crest"].astype(int)
    top = np.empty(N, int)
    for i in range(N):
        lo, hi = max(crest[i] - 10, 0), min(crest[i] + 60, N)
        j = lo + int(np.argmax(east[i, lo:hi]))
        while j > 0 and east[i, j - 1] > 20:
            j -= 1
        top[i] = j
    return ndi.median_filter(top, 9, mode="nearest")


def zone_stats(z):
    """Per zone x 250 m band: the tile measures plus mid roughness (80-300 m knobs and hollows)."""
    from relief import forms
    s, asp = slope_aspect(z)
    rough = z - ndi.gaussian_filter(z, 2)
    mid = ndi.gaussian_filter(z, 2) - ndi.gaussian_filter(z, 8)
    hollow = ndi.laplace(ndi.gaussian_filter(z, 3)) > 0
    crest = cliff_top(z)
    d = (np.arange(N)[None, :] - crest[:, None]) * CELL           # m east of this row's cliff top
    bands = np.array_split(np.arange(N), NB)
    out = {k: np.full((len(ZONES), NB), np.nan) for k in ZW}
    for zi, (_, lo, hi) in enumerate(ZONES):
        for bi, rows in enumerate(bands):
            m = np.zeros(z.shape, bool); m[rows] = True; m &= (d >= lo) & (d < hi)
            if m.sum() < 20:
                continue
            st, at = s[m], np.radians(asp[m])
            out["height"][zi, bi] = z[m].mean() - z.mean()
            out["relief"][zi, bi] = np.percentile(z[m], 90) - np.percentile(z[m], 10)
            out["slope"][zi, bi] = np.median(st)
            out["steep"][zi, bi] = 100 * (st > 30).mean()
            out["flat"][zi, bi] = 100 * (st < 3).mean()
            out["facing"][zi, bi] = np.degrees(np.arctan2((st * np.sin(at)).sum(), (st * np.cos(at)).sum())) % 360
            out["rough"][zi, bi] = rough[m].std()
            out["mid"][zi, bi] = mid[m].std()
            out["hollow"][zi, bi] = 100 * hollow[m].mean()
    return out, crest


ZW = {**WORDS, "mid": ("knobs and hollows 80-300 m", "m", "too lumpy", "too plain")}


def find(z3, zo):
    """Zone faults (by form, along the ridge) plus crest-line faults, ranked by size."""
    (a, c3c), (b, _) = zone_stats(z3), zone_stats(zo)
    faults = []
    for k in ZW:
        if k == "facing":
            d = (b[k] - a[k] + 180) % 360 - 180
            scale = np.full(len(ZONES), 45.0)
            d = np.where(a["slope"] < 4, 0, d)
        else:
            d = b[k] - a[k]
            # C3's own spread inside each zone, with a floor so near-constant zones don't blow up small differences (builder's choice)
            fl = FLOOR[ZW[k][1]] * (0.1 if k in ("rough", "mid") else 1)        # absolute: 2 m for rough/mid (review 3)
            if k in ("relief", "rough", "mid"):
                fl = np.maximum(fl, 0.2 * np.abs(np.nanmedian(a[k], axis=1)))
            scale = np.maximum(np.nanstd(a[k], axis=1), np.maximum(fl, 1e-6))
        zs = np.nan_to_num(d / scale[:, None])
        for zi, (zname, lo, hi) in enumerate(ZONES):
            for sign in (1, -1):
                lab, n = ndi.label(sign * zs[zi] > LIMIT)
                for r in range(1, n + 1):
                    m = lab == r
                    bi = np.nonzero(m)[0]
                    rows = np.r_[np.array_split(np.arange(N), NB)[bi[0]][0], np.array_split(np.arange(N), NB)[bi[-1]][-1] + 1]
                    cx = np.median(c3c[rows[0]:rows[1]]) * CELL
                    faults.append({
                        "measure": k, "zone": zname, "sign": sign, "what": f"{zname}: {ZW[k][2 if sign > 0 else 3]} ({ZW[k][0]})",
                        "size": float((sign * zs[zi][m] - LIMIT).sum() + m.sum() * 0.25), "tiles": int(m.sum()),
                        "box_m": [int(np.clip(cx + max(lo, -1500), 0, 4000)), int(np.clip(cx + min(hi, 2500), 0, 4000)),
                                  int(rows[0] * CELL), int(rows[1] * CELL)],
                        "c3": float(np.nanmean(a[k][zi][m])), "out": float(np.nanmean(b[k][zi][m])), "unit": ZW[k][1],
                    })
    faults += crest_faults(z3, zo)
    for f in faults:
        f["later"] = (f["measure"], f.get("zone")) in LATER
        if f["later"]:
            f["what"] += " [erosion stage]"
    faults.sort(key=lambda f: (f["later"], -f["size"]))
    faults = merge(faults)
    ra, rb = rose(z3), rose(zo)
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    rose_rows = [{"faces": d, "c3_pct": round(x, 1), "out_pct": round(y, 1), "diff": round(y - x, 1)} for d, x, y in zip(dirs, ra, rb)]
    return faults, rose_rows


def merge(faults):
    """One place, one fault: a fault in the same zone overlapping a bigger one by over half its length joins it as "also"."""
    kept = []
    for f in faults:
        y0, y1 = f["box_m"][2:]
        host = next((g for g in kept if f.get("zone") and g.get("zone") == f["zone"] and g["later"] == f["later"]
                     and min(y1, g["box_m"][3]) - max(y0, g["box_m"][2]) > 0.5 * (y1 - y0)), None)
        if host is None:
            kept.append(f)
        else:
            host.setdefault("also", []).append(f["what"].split(": ", 1)[1])
    return kept


def find_tiles(z3, zo):
    """The first method (500 m tiles), kept for comparison; the review found its limits set by the ridge's spread."""
    a, b = tile_stats(z3), tile_stats(zo)
    faults = []
    for k in WORDS:
        if k == "facing":
            d = (b[k] - a[k] + 180) % 360 - 180
            scale = 45.0
            d = np.where(a["slope"] < 4, 0, d)          # facing means nothing on near-flat tiles
        else:
            d = b[k] - a[k]
            scale = max(a[k].std(), 1e-6)
        zs = d / scale
        for sign in (1, -1):
            lab, n = ndi.label(sign * zs > LIMIT)
            for r in range(1, n + 1):
                m = lab == r
                ii, jj = np.nonzero(m)
                faults.append({
                    "measure": k, "sign": sign, "what": f"{WORDS[k][2 if sign > 0 else 3]} ({WORDS[k][0]})",
                    "size": float((sign * zs[m] - LIMIT).sum() + m.sum() * 0.25),
                    "tiles": int(m.sum()), "box_m": [int(jj.min() * 500), int((jj.max() + 1) * 500), int(ii.min() * 500), int((ii.max() + 1) * 500)],
                    "c3": float(np.mean(a[k][m])), "out": float(np.mean(b[k][m])), "unit": WORDS[k][1],
                })
    faults += crest_faults(z3, zo)
    faults.sort(key=lambda f: -f["size"])
    ra, rb = rose(z3), rose(zo)
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    rose_rows = [{"faces": d, "c3_pct": round(x, 1), "out_pct": round(y, 1), "diff": round(y - x, 1)} for d, x, y in zip(dirs, ra, rb)]
    return faults, rose_rows


def crest_faults(z3, zo, off_m=150.0, prom_frac=0.65, min_rows=5):
    """Line faults the tiles can't see: rows where the output's crest sits more than 150 m off C3's (kinks), or stands
    under 65 % as high above the ground within 500 m as C3's (the ridge fading). Runs of 5+ rows (100 m). 0.65 was set
    knowing the author-named southern fade (prominence there is 50-70 % of C3's); logged in the M03 card."""
    c3c, ocr = cliff_top(z3), cliff_top(zo)          # the cliff top, not the highest point (review 3: C3's north top is a plateau)
    def prom(z, c):
        r = np.arange(N)
        lo = np.array([z[i, max(c[i] - 25, 0):c[i] + 26].min() for i in r])
        return z[r, c] - lo
    p3, po = prom(z3, c3c), prom(zo, ocr)
    out = []
    for name, bad, word in (("crest_offset", np.abs(ocr - c3c) * CELL > off_m, "crest off C3's line"),
                            ("crest_prominence", po < prom_frac * p3, "ridge fades (crest stands low)")):
        lab, n = ndi.label(bad)
        for r in range(1, n + 1):
            rows = np.nonzero(lab == r)[0]
            if len(rows) < min_rows:
                continue
            cx = int(np.median(np.r_[ocr[rows], c3c[rows]]) * CELL)
            val = (np.mean(ocr[rows] - c3c[rows]) * CELL) if name == "crest_offset" else float(np.mean(po[rows]))
            ref = 0.0 if name == "crest_offset" else float(np.mean(p3[rows]))
            out.append({"measure": name, "sign": int(np.sign(val - ref)) or 1,
                        "what": f"{word}" + (f", {'east' if val > 0 else 'west'}" if name == "crest_offset" else ""),
                        "size": float(len(rows) / 10 + abs(val - ref) / 100), "tiles": 0,
                        "box_m": [cx - 300, cx + 300, int(rows.min() * CELL), int((rows.max() + 1) * CELL)],
                        "c3": ref, "out": float(val), "unit": "m"})
    return out


def where(box):
    """Plain place name for a box in m (x east, y from the north edge)."""
    x0, x1, y0, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ns = "north" if cy < 1333 else "south" if cy > 2667 else "middle"
    ew = "west" if cx < 1333 else "east" if cx > 2667 else "centre"
    return f"{ns} {ew}, {4000 - y1:.0f}-{4000 - y0:.0f} m N, {x0}-{x1} m E"


def picture(z3, zo, faults, rose_rows, title, path, top=10):
    fig = plt.figure(figsize=(13, 5.6), dpi=100)
    ax = [fig.add_axes([0.0, 0.0, 0.33, 0.93]), fig.add_axes([0.335, 0.0, 0.33, 0.93]), fig.add_axes([0.69, 0.0, 0.31, 0.93])]
    ext = [0, 4000, 4000, 0]
    for a, z, t in ((ax[0], z3, "C3 (real)"), (ax[1], zo, title)):
        a.imshow(cm.hillshade(z, CELL), cmap="gray", vmin=0, vmax=1, extent=ext); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=8)
    cols = plt.cm.tab10.colors
    for i, f in enumerate(faults[:top]):
        x0, x1, y0, y1 = f["box_m"]
        for a in ax[:2]:
            a.add_patch(plt.Rectangle((x0 + 15 * i % 60, y0 + 15 * i % 60), x1 - x0 - 30 * i % 120, y1 - y0 - 30 * i % 120,
                                      fill=False, ec=cols[i % 10], lw=1.8, ls="-" if a is ax[1] else "--"))
        ax[1].text(x0 + 40, y0 + 160, str(i + 1), color="white", fontsize=9, weight="bold", bbox=dict(fc=cols[i % 10], lw=0, pad=1))
    ax[2].axis("off")
    lines = [f"{i + 1}. {f['what']}: {f['out']:.0f} vs C3 {f['c3']:.0f} {f['unit']}\n    {where(f['box_m'])}"
             + (f"\n    also: {'; '.join(a.split(' (')[0] for a in f['also'])}" if f.get("also") else "") for i, f in enumerate(faults[:top])]
    rose_txt = "Faces (slope-weighted %), C3 / output:\n" + "  ".join(f"{r['faces']} {r['c3_pct']:.0f}/{r['out_pct']:.0f}" for r in rose_rows)
    ax[2].text(0, 1, "Faults found, biggest first (zones from the cliff top, 250 m bands)\n\n" + "\n".join(lines) + "\n\n" + rose_txt, va="top", fontsize=7.2, family="monospace", wrap=True)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path


def step5(**dials):
    """C3 and relief step 5 (Seed 42, C3 preset), with any recipe dials overridden (the fixes)."""
    from dataclasses import replace
    from relief import legacy_generator as g, steps as s
    r = replace(g.C3_PRESET, seed=42, **dials)
    st = {}
    g.generate(r, st)
    return s.c3(), s.north_up(r, st["detail"])


def before_after(z3, zb, za, label, path):
    """The pass picture for one fix: C3, before, after, same marks (crest red, cliff orange, flat floor blue)."""
    from relief import forms
    fig, ax = plt.subplots(1, 3, figsize=(12, 4.4), dpi=100)
    for a, z, t in zip(ax, (z3, zb, za), ("C3 (real)", "Step 5 before", f"After: {label}")):
        forms.panel(a, z, forms.marks(z), (0, 4000, 0, 4000), {"crest", "steep", "flat"}, t)
    fig.text(0.5, 0.0, "North up, 4 x 4 km. Red = crest; orange = slope over 30 deg; blue = flat (under 3 deg, lowest 40 %).", ha="center", fontsize=7)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path


def main(tag="relief_step5", *overrides):
    """overrides: recipe dials as key=value (floats), e.g. east_up_shape=3."""
    dials = {k: float(v) for k, v in (o.split("=") for o in overrides)}
    z3, zo = step5(**dials)
    faults, rose_rows = find(z3, zo)
    self_faults, _ = find(z3, z3)
    out = cm.GEN / "out"; out.mkdir(exist_ok=True)
    np.save(out / f"{tag}_z.npy", zo.astype(np.float32))
    (out / f"{tag}_faults.json").write_text(json.dumps({"self_check_faults": len(self_faults), "faults": faults, "rose": rose_rows}, indent=1))
    print(picture(z3, zo, faults, rose_rows, "Relief step 5, Seed 42", out / f"{tag}_faults.png"))
    print(f"self-check (C3 against C3): {len(self_faults)} faults")
    if dials:
        print(before_after(z3, step5()[1], zo, ", ".join(overrides), out / f"{tag}_before_after.png"))
    for i, f in enumerate(faults[:15]):
        print(f"{i + 1:2d}. size {f['size']:5.1f}  {f['what']:48s} out {f['out']:7.1f} C3 {f['c3']:7.1f} {f['unit']:3s}  {where(f['box_m'])}")
    for r in rose_rows:
        print(r)


if __name__ == "__main__":
    main(*sys.argv[1:])
