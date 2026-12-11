"""Read-only follow-up checks for ticket 04 (steps 4a-4e). Thresholds fixed before the run.

Usage: python steps4.py <dem.tif> <out_dir>

4a Hardness vs transient. For each dip stream leaving C3's west edge (as check b), walk the
   longest channel from outlet to head; local steepness ks = S * A^0.45 (reference theta fixed),
   smoothed over 5 cells; knickpoint = the largest rise of ks over 200 m along the path.
   Record its distance west of the crest and its height. Points to a strike-parallel hard bed
   if the knickpoints' distance-from-crest IQR < 200 m; to a migrating wave if their height
   IQR < 30 m and their distance IQR >= 200 m; to neither otherwise.
4b Diagonal valley. Along the 16 km strip, per row: the valley low line = the lowest point of
   the sigma-40 m surface between 300 m and 3000 m east of the crest. Offset from crest vs y.
   Points to "swept" if the offset outside C3 also moves by >= 500 m over 4 km somewhere;
   to "placed in C3" if C3's change (max - min) is more than twice any other 4 km window's.
4c Crest peaks. Crest height = max of the 20 m surface within +-100 m of the D1 crest, per row,
   minus a 2 km running mean. Peaks and saddles: extremes within +-200 m, prominence >= 20 m.
   Spacing CV as check (c). Compared with 02's saddles (477 m at y~500; 500-535 m at y~700-1100;
   573 m at y~2100).
4d Apron slope, 02's way. Rows at y 400-700 (south) and 3300-3600 (north). Foot = the first
   cell east of the crest after the steepest cell where slope stays under 20 deg for 3 cells;
   end = the first cell within 10 m of the row's lowest point within 3 km east of the crest.
   Points to "steepens north" if north median > south median.
4e Texture recurrence with power. Detail = z20 - Gaussian(120 m); 160 m patches (8 x 8).
   C3 patches vs (i) the ring outside C3 + 400 m, (ii) an equal-size library from a far block of
   the DEM (rows 400-1600, cols 400-1600). Points to "detail recurs locally" if the ring's
   median best error is lower than the far block's by >= 0.05.
"""
import json
import sys

import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from signatures import blur, bm, flow, running_mean, strip_crest  # noqa: E402

NUM = {}


def step_4a(dem, out):
    cell = 20.0
    z = bm(dem[3200:4400, 2400:3600])
    zf, rec, A, dist, order = flow(z, cell)
    nr, nc = z.shape
    L = blur(z, 6.0)
    crest = np.array([240 + int(np.argmax(L[r, 240:290])) for r in range(nr)])
    chan = (A >= 0.05e6).ravel()
    Ar = A.ravel(); zr = zf.ravel()
    outlets = [r * nc + 200 for r in range(200, 400) if chan[r * nc + 200] and rec[r * nc + 200] >= 0
               and rec[r * nc + 200] % nc < 200]
    # donors: for each cell, the upstream channel neighbour with the largest area
    best_up = -np.ones(nr * nc, int)
    for i in np.where(chan & (rec >= 0))[0]:
        j = rec[i]
        if best_up[j] < 0 or Ar[i] > Ar[best_up[j]]:
            best_up[j] = i
    knicks = []
    paths = []
    for o in outlets:
        p = [o]
        while best_up[p[-1]] >= 0 and (best_up[p[-1]] % nc) >= 200:
            p.append(best_up[p[-1]])
        if len(p) < 15:
            continue
        p = np.array(p)
        S = np.maximum((zr[p[1:]] - zr[p[:-1]]) / np.maximum(dist[p[1:]], 1), 1e-4)
        ks = S * Ar[p[1:]] ** 0.45
        ks = running_mean(ks, 5)
        w = 10
        rise = ks[w:] - ks[:-w]
        k = int(np.argmax(rise)) + w
        cidx = p[1:][k]
        r, c = divmod(cidx, nc)
        knicks.append({"row": int(r), "col": int(c), "z": float(zr[cidx]),
                       "dist_west_of_crest_m": float((crest[r] - c) * cell)})
        paths.append(p)
    d = np.array([k["dist_west_of_crest_m"] for k in knicks]); h = np.array([k["z"] for k in knicks])
    iqr = lambda v: float(np.percentile(v, 75) - np.percentile(v, 25))
    di, hi = iqr(d), iqr(h)
    verdict = ("strike-parallel hard bed" if di < 200 else
               "migrating wave" if hi < 30 else "neither")
    NUM["4a_knickpoints"] = {"streams": len(knicks), "dist_west_of_crest_m": sorted(d.tolist()),
                             "z_m": sorted(h.tolist()), "dist_IQR_m": di, "z_IQR_m": hi, "verdict": verdict}
    return knicks, paths, crest


def step_4b(z, cf, out):
    Z = blur(z, 2.0)
    nr, nc = Z.shape
    off = np.full(nr, np.nan); low = np.full(nr, np.nan)
    for r in range(nr):
        lo, hi = int(cf[r] + 15), int(min(nc - 1, cf[r] + 150))
        k = lo + int(np.argmin(Z[r, lo:hi]))
        off[r] = (k - cf[r]) * 20.0; low[r] = k
    ys = 16000 - np.arange(nr) * 20.0          # metres north of the strip's south edge
    win = 200                                 # 4 km
    changes = []
    for s in range(0, nr - win + 1, 10):
        changes.append((ys[s + win - 1], float(np.ptp(off[s:s + win]))))
    c3 = float(np.ptp(off[400:600]))
    others = [v for (y0, v) in changes if not (4000 - 2000 < y0 < 8000 + 2000)]
    NUM["4b_diagonal_valley"] = {
        "C3_offset_change_m": c3,
        "other_4km_windows_offset_change_max_m": float(max(others)) if others else None,
        "verdict": ("placed in C3" if others and c3 > 2 * max(others) else
                    "swept" if others and max(others) >= 500 else "unclear")}
    return off, low


def step_4c(z, cf, out):
    nr, nc = z.shape
    ch = np.array([z[r, max(0, int(cf[r]) - 5):int(cf[r]) + 6].max() for r in range(nr)])
    det = ch - running_mean(ch, 101)
    ext = []
    for r in range(10, nr - 10):
        seg = det[r - 10:r + 11]
        if det[r] == seg.max() or det[r] == seg.min():
            ext.append(r)
    keep = []
    for i, r in enumerate(ext):
        nb = [det[q] for q in ext[max(0, i - 1):i + 2] if q != r]
        if nb and min(abs(det[r] - v) for v in nb) >= 20:
            keep.append(r)
    peaks = [r for r in keep if det[r] > 0]
    sp = np.diff(np.array(peaks) * 20.0)
    ys = 16000 - np.arange(nr) * 20.0
    c3_sad = [(round(ys[r] - 4000), round(float(ch[r]))) for r in keep if det[r] < 0 and 4000 <= ys[r] < 8000]
    c3_pk = [(round(ys[r] - 4000), round(float(ch[r]))) for r in keep if det[r] > 0 and 4000 <= ys[r] < 8000]
    NUM["4c_crest"] = {"peaks_16km": len(peaks),
                       "peak_spacing_m_min_median_max": [float(sp.min()), float(np.median(sp)), float(sp.max())],
                       "peak_spacing_cv": float(sp.std() / sp.mean()),
                       "C3_saddles_y_z": c3_sad, "C3_peaks_y_z": c3_pk,
                       "verdict": "rhythmic" if sp.std() / sp.mean() < 0.25 else "irregular"}
    return ch, keep


def step_4d(z, cf):
    res = {}
    for name, (y0, y1) in {"south": (400, 700), "north": (3300, 3600)}.items():
        vals = []
        for y in range(y0, y1, 20):
            r = 400 + int((4000 - y) / 20)
            prof = z[r]; c0 = int(round(cf[r]))
            s = np.degrees(np.arctan(np.abs(np.gradient(prof, 20.0))))
            k = c0 + int(np.argmax(s[c0:c0 + 40]))
            foot = None
            for i in range(k, k + 100):
                if (s[i:i + 3] < 20).all():
                    foot = i; break
            seg = prof[c0:c0 + 150]; zmin = seg.min()
            end = next(i for i in range(foot, c0 + 150) if prof[i] <= zmin + 10)
            w = (end - foot) * 20.0
            if w > 0:
                vals.append((float(np.degrees(np.arctan((prof[foot] - prof[end]) / w))), w))
        v = np.array(vals)
        res[name] = {"slope_deg_median": float(np.median(v[:, 0])), "width_m_median": float(np.median(v[:, 1]))}
    res["verdict"] = "steepens north" if res["north"]["slope_deg_median"] > res["south"]["slope_deg_median"] else "gentler north"
    res["02_says"] = "about 7 deg over about 540 m (south); about 13 deg over about 1,360 m (north)"
    NUM["4d_apron_02_way"] = res


def step_4e(dem):
    def detail(a):
        z = bm(a); return z - blur(z, 6.0)
    ring = detail(dem[3200:4400, 2400:3600]); far = detail(dem[400:1600, 400:1600])
    n = 8
    def patches(a, r0, r1, c0, c1, stride, excl=None):
        P = []
        for r in range(r0, r1 - n + 1, stride):
            for c in range(c0, c1 - n + 1, stride):
                if excl is not None and excl[r:r + n, c:c + n].any():
                    continue
                p = a[r:r + n, c:c + n].ravel(); P.append(p - p.mean())
        return np.array(P)
    ex = np.zeros(ring.shape, bool); ex[180:420, 180:420] = True
    libr = patches(ring, 0, 600, 0, 600, 4, ex)
    libf = patches(far, 0, 600, 0, 600, 4)
    rng = np.random.default_rng(0)
    libf = libf[rng.choice(len(libf), size=min(len(libf), len(libr)), replace=False)]
    q = patches(ring, 200, 400, 200, 400, 8)
    q = q[(q ** 2).sum(1) > 1e-6]
    def best(lib):
        l2 = (lib ** 2).sum(1); e = []
        for i in range(0, len(q), 128):
            B = q[i:i + 128]
            d2 = (B ** 2).sum(1)[:, None] + l2[None, :] - 2 * B @ lib.T
            e.extend(np.sqrt(np.maximum(d2.min(1), 0)) / np.sqrt((B ** 2).sum(1)))
        return np.array(e)
    er, ef = best(libr), best(libf)
    NUM["4e_texture"] = {"c3_patches": len(q), "library_each": len(libr),
                         "median_best_error_ring": float(np.median(er)), "median_best_error_far": float(np.median(ef)),
                         "verdict": "detail recurs locally" if np.median(ef) - np.median(er) >= 0.05 else "not local"}


def main(dem_path, out):
    dem = np.array(Image.open(dem_path), dtype=np.float64)
    knicks, paths, crest_ring = step_4a(dem, out)
    z, cf = strip_crest(dem)
    off, low = step_4b(z, cf, out)
    ch, keep = step_4c(z, cf, out)
    step_4d(z, cf)
    step_4e(dem)
    np.savez(f"{out}/steps4_lines.npz", cf=cf, low=low, off=off, ch=ch, keep=np.array(keep),
             knicks=np.array([[k["row"], k["col"]] for k in knicks]))
    # along-strike plots
    ys = 16000 - np.arange(len(cf)) * 20.0
    fig, axs = plt.subplots(2, 1, figsize=(11, 6))
    axs[0].plot(ys, off, "b-"); axs[0].set_ylabel("valley low line, m east of crest")
    axs[0].set_title("(4b) where the valley sits east of the crest, along 16 km")
    axs[1].plot(ys, ch, "k-")
    kk = np.array(keep)
    axs[1].plot(ys[kk], ch[kk], "ro", ms=4); axs[1].set_ylabel("crest height (m)")
    axs[1].set_title("(4c) crest height along the ridge; red = peaks and saddles (prominence >= 20 m)")
    for ax in axs:
        ax.axvspan(4000, 8000, color="orange", alpha=0.15, label="C3")
        ax.axvspan(12000, 16000, color="green", alpha=0.1, label="C5")
        ax.set_xlabel("metres north of the ring's south edge"); ax.legend(loc="upper left")
    fig.tight_layout(); fig.savefig(f"{out}/steps4_along_strike.png", dpi=110); plt.close(fig)
    with open(f"{out}/steps4_numbers.json", "w") as f:
        json.dump(NUM, f, indent=1)
    print(json.dumps(NUM, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
