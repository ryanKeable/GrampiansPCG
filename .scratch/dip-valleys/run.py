"""Layer 3 dips run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, plus two checks.
Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/dip-valleys/run.py <tag>
Pit check: priority-flood fill (as 04's check b) on the 10 m heights, with and without the dips
term; the deepest fill and the area filled over 1 m. Spacing: 04's check c on the Patch (20 m block
mean, sigma 40 m, the line 600 m west of the crest minus a 1 km running mean; valleys = lowest within
+-150 m and 10 m under the lower flanking high within 800 m)."""
import heapq
import json
import sys
from pathlib import Path

import numpy as np

from pgen import build, crest, dips

OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
OUT.mkdir(parents=True, exist_ok=True)


def fill(z):
    nr, nc = z.shape
    zf = z.copy(); seen = np.zeros(z.shape, bool); h = []
    for r in range(nr):
        for c in range(nc):
            if r in (0, nr - 1) or c in (0, nc - 1):
                heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
    while h:
        zc, r, c = heapq.heappop(h)
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
                    seen[rr, cc] = True
                    zf[rr, cc] = max(z[rr, cc], zc)
                    heapq.heappush(h, (zf[rr, cc], rr, cc))
    return zf - z


def blur(a, s):
    r = int(np.ceil(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)


def spacing(z, xc):
    zb = blur(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)), 2.0)
    cf = xc.reshape(200, 2).mean(axis=1) / 20 - 0.5
    line = np.array([np.interp(cf[r] - 30, np.arange(200), zb[r]) for r in range(200)])
    ok = cf - 30 >= 0
    n = 51; hh = n // 2; c = np.concatenate([[0], np.cumsum(np.pad(line, (hh, hh), mode="edge"))])
    det = line - (c[n:] - c[:-n]) / n
    mins = [r for r in range(7, 193) if ok[r] and det[r] == det[r - 7:r + 8].min()
            and min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10]
    ym = 4000 - (np.array(mins) + 0.5) * 20
    sp = -np.diff(ym)
    return ym.round().tolist(), (float(sp.std() / sp.mean()) if len(sp) > 2 else None)


res = {}
for s in (42, 101, 202, 303):
    z, xc, h, info = build(s)
    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
    ln = crest.line(s)
    zd = dips.term(s, ln.xc, ln.pk)[0]
    f1, f0 = fill(z), fill(z - zd)
    # harder case: the dips alone on a plane falling west at 80 m/km (gentler than any dip slope here)
    plane = (np.arange(400) * 10.0)[None, :]
    fp, fp20, fp0 = fill(zd + 0.08 * plane), fill(zd + 0.02 * plane), fill(zd)
    ys, cv = spacing(z, xc)
    hd = np.array([h for h in info["dip_heads_y"] if 0 <= h <= 4000]); hg = np.diff(hd)
    hcv = round(float(hg.std() / hg.mean()), 2) if len(hg) > 1 else None
    res[s] = {"heads_y": info["dip_heads_y"], "deepest_cut_m": round(float(-zd.min()), 1),
              "pit_max_m_with": round(float(f1.max()), 2), "pit_max_m_without": round(float(f0.max()), 2),
              "pit_area_over_1m_ha_with": round(float((f1 > 1).sum() * 0.01), 2),
              "pit_area_over_1m_ha_without": round(float((f0 > 1).sum() * 0.01), 2),
              "pit_max_m_dips_on_plane": round(float(fp.max()), 2),
              "pit_max_m_dips_on_20m_per_km_plane": round(float(fp20.max()), 2),
              "pit_max_m_dips_on_flat": round(float(fp0.max()), 2),
              "heads_in_patch_spacing_cv": hcv,
              "valleys_600m_west_y": ys, "spacing_cv": None if cv is None else round(cv, 2)}
    print(s, res[s])
(OUT / "measure.json").write_text(json.dumps(res, indent=1))
