"""D1, read-only: can C3's large form be rebuilt from its neighbours' cross-sections? (ticket 04)

The cheapest disproof of "C3 is one draw from a procedural process that also made its
neighbours along the ridge". Nothing here is a generator: it reads the DEM and draws pictures.

Usage: python disproof_d1.py <dem.tif> <out_dir>

Fixed before the run (do not tune after seeing results; the stop rule allows one fix of the
crest tracker only):
  * strip: DEM rows 2800-4400 (C5's top edge to the ring's south edge; 16 km along the ridge),
    cols 2400-3800; worked at 20 m (2x2 block mean);
  * large form = Gaussian blur, sigma 120 m (the scale split the record uses);
  * crest = the large form's max within +-300 m of the previous row's crest, tracked N and S from
    C3's summit (DEM row 3655, col 2933), then a 300 m running median;
  * profile = large-form heights at offsets -1500 .. +3000 m from the crest, every 20 m;
  * basis = SVD of the profiles of every row OUTSIDE the target cell (leave the target out);
  * reconstruction: target rows projected on the mean profile + k components (k = 0, 1, 2, 4),
    then the k coefficients smoothed along strike with a 400 m running mean, so the result is a
    sweep (a few smooth curves along y), not a per-row copy;
  * targets: C3 (rows 3600-4000) and C5 (rows 2800-3200).
Outputs: d1_<cell>.png panels, d1_profiles_<cell>.png, d1_coeffs.png, d1_numbers.json.
The numbers only diagnose; the author's look at the panels decides.
"""
import json
import sys

import numpy as np
from PIL import Image, ImageDraw

R0, R1, C0, C1 = 2800, 4400, 2400, 3800
CELL = 20.0
SIGMA_M = 120.0
OFF_W, OFF_E = -1500.0, 3000.0
SEARCH_M = 300.0
MED_M = 300.0
COEF_SMOOTH_M = 400.0
KS = (0, 1, 2, 4)
SUMMIT = (3655, 2933)          # DEM row, col of C3's 912.7 m summit (10 m grid)
TARGETS = {"c3": (3600, 4000, 2800, 3200), "c5": (2800, 3200, 2800, 3200)}


def gauss1d(sigma_px):
    r = int(np.ceil(3 * sigma_px))
    x = np.arange(-r, r + 1)
    k = np.exp(-0.5 * (x / sigma_px) ** 2)
    return k / k.sum(), r


def blur(a, sigma_px):
    k, r = gauss1d(sigma_px)
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)
    return p


def running(v, n, fn):
    h = n // 2
    out = np.empty_like(v)
    for i in range(len(v)):
        out[i] = fn(v[max(0, i - h): i + h + 1], axis=0)
    return out


def hillshade(z, cell, az=315.0, alt=45.0, ve=2.0):
    gy, gx = np.gradient(z * ve, cell)
    dzdx, dzdy = gx, -gy
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdx, -dzdy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)


def to_img(hs, size=400, nanmask=None):
    g = (hs * 255).astype(np.uint8)
    rgb = np.stack([g, g, g], -1)
    if nanmask is not None:
        rgb[nanmask] = (200, 170, 170)
    return Image.fromarray(rgb).resize((size, size), Image.NEAREST)


def label(img, text):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width, 14], fill=(255, 255, 255))
    d.text((3, 1), text, fill=(0, 0, 0))
    return img


GAP = None   # set by argv[3] == "nogap": strip rows (20 m) where the ridge is broken, dropped from the basis


def main(dem_path, out):
    dem = np.array(Image.open(dem_path), dtype=np.float64)
    s = dem[R0:R1, C0:C1]
    z = s.reshape(s.shape[0] // 2, 2, s.shape[1] // 2, 2).mean(axis=(1, 3))   # 20 m
    L = blur(z, SIGMA_M / CELL)
    nr, nc = L.shape

    # crest tracking from C3's summit, north then south
    sr, sc = (SUMMIT[0] - R0) // 2, (SUMMIT[1] - C0) // 2
    w = int(SEARCH_M / CELL)
    crest = np.zeros(nr, dtype=int)
    crest[sr] = sc
    for step in (-1, 1):
        r, c = sr + step, sc
        while 0 <= r < nr:
            lo, hi = max(0, c - w), min(nc, c + w + 1)
            c = lo + int(np.argmax(L[r, lo:hi]))
            crest[r] = c
            r += step
    # fix 1 (the one allowed crest-tracker fix): sub-cell crest path, so rows are not offset
    # against each other in whole 20 m steps; profiles are read by linear interpolation.
    crest_f = running(running(crest.astype(float), int(MED_M / CELL) | 1, np.median),
                      int(MED_M / CELL) | 1, np.mean)
    crest_s = np.round(crest_f).astype(int)

    offs = np.arange(int(OFF_W / CELL), int(OFF_E / CELL) + 1)
    colsf = crest_f[:, None] + offs[None, :]
    valid = (colsf >= 0) & (colsf <= nc - 1)
    c0 = np.clip(np.floor(colsf).astype(int), 0, nc - 2)
    fr = np.clip(colsf - c0, 0, 1)
    ri = np.arange(nr)[:, None]
    P = np.where(valid, L[ri, c0] * (1 - fr) + L[ri, c0 + 1] * fr, np.nan)
    rows_ok = valid.all(axis=1)

    numbers = {"crest_col_range_20m": [int(crest_s.min()), int(crest_s.max())],
               "rows_with_full_profile": int(rows_ok.sum()), "rows": nr}
    coeff_plot = {}
    for name, (tr0, tr1, tc0, tc1) in TARGETS.items():
        t0, t1 = (tr0 - R0) // 2, (tr1 - R0) // 2
        in_t = np.zeros(nr, bool)
        in_t[t0:t1] = True
        basis_rows = rows_ok & ~in_t
        if GAP is not None:
            basis_rows[GAP[0]:GAP[1]] = False
        B = P[basis_rows]
        mu = B.mean(axis=0)
        U, S, Vt = np.linalg.svd(B - mu, full_matrices=False)
        var = S ** 2 / (S ** 2).sum()
        T = P[t0:t1]
        tgt_ok = rows_ok[t0:t1]
        res = {"basis_rows": int(basis_rows.sum()),
               "basis_var_explained_k1_k2_k4": [float(var[:1].sum()), float(var[:2].sum()), float(var[:4].sum())],
               "target_rows_full_profile": int(tgt_ok.sum())}
        recon = {}
        for k in KS:
            if k == 0:
                R = np.repeat(mu[None, :], t1 - t0, axis=0)
            else:
                V = Vt[:k]
                Tf = np.where(np.isnan(T), mu, T)
                c = (Tf - mu) @ V.T
                c = running(c, int(COEF_SMOOTH_M / CELL) | 1, np.mean)
                R = mu + c @ V
                if k == max(KS):
                    cb = (B - mu) @ V.T
                    coeff_plot[name] = (c, cb, np.arange(t0, t1))
            recon[k] = R
            err = (R - T)[tgt_ok]
            res[f"rms_m_k{k}"] = float(np.sqrt(np.nanmean(err ** 2)))
        numbers[name] = res

        # map back to the target cell's own frame (x 0..4000 m, 200 columns at 20 m)
        cc0 = (tc0 - C0) // 2
        real = L[t0:t1, cc0:cc0 + 200]
        panels = [label(to_img(hillshade(z[t0:t1, cc0:cc0 + 200], CELL)), f"{name.upper()} 20 m (detail)"),
                  label(to_img(hillshade(real, CELL)), f"{name.upper()} large form (sigma 120 m)")]
        for k in KS:
            F = np.full((t1 - t0, 200), np.nan)
            xg = np.arange(200)
            for i in range(t1 - t0):
                xo = crest_f[t0 + i] + offs - cc0
                m = (xg >= xo[0]) & (xg <= xo[-1])
                F[i, m] = np.interp(xg[m], xo, recon[k][i])
            nanm = np.isnan(F)
            Ff = np.where(nanm, real, F)
            panels.append(label(to_img(hillshade(Ff, CELL), nanmask=nanm),
                                f"rebuilt from neighbours, k={k}"))
            if k == max(KS):
                d = Ff - real
                lim = 60.0
                v = np.clip(d / lim, -1, 1)
                rgb = np.stack([(255 * (1 - np.clip(-v, 0, 1))).astype(np.uint8),
                                (255 * (1 - np.abs(v))).astype(np.uint8),
                                (255 * (1 - np.clip(v, 0, 1))).astype(np.uint8)], -1)
                panels.append(label(Image.fromarray(rgb).resize((400, 400), Image.NEAREST),
                                    "left over, k=4 (red high, blue low, +-60 m)"))
        # crest line overlay on the detail panel
        dimg = panels[0]
        d = ImageDraw.Draw(dimg)
        pts = [((crest_f[t0 + i] - cc0) * 2 + 1, i * 2 + 1) for i in range(t1 - t0)]
        d.line(pts, fill=(255, 0, 0), width=1)
        sheet = Image.new("RGB", (400 * 4, 400 * 2), "white")
        for i, p in enumerate(panels[:8]):
            sheet.paste(p, ((i % 4) * 400, (i // 4) * 400))
        sheet.save(f"{out}/d1_{name}{SUF}.png")

        # cross-sections at four y positions (Patch metres from the cell's south edge)
        prof = Image.new("RGB", (1200, 800), "white")
        dd = ImageDraw.Draw(prof)
        for j, ym in enumerate((500, 1500, 2800, 3500)):
            i = (t1 - t0) - 1 - int(ym / CELL)
            ox, oy = (j % 2) * 600, (j // 2) * 400
            zmin, zmax = 250.0, 1000.0
            def pt(o, h):
                return (ox + 20 + (o - offs[0]) * 560 / len(offs), oy + 380 - (h - zmin) * 340 / (zmax - zmin))
            for series, col in ((T[i], (0, 0, 0)), (recon[0][i], (150, 150, 150)), (recon[max(KS)][i], (220, 60, 0))):
                dd.line([pt(o, h) for o, h in zip(offs, series) if np.isfinite(h)], fill=col, width=2)
            dd.text((ox + 25, oy + 25), f"{name.upper()} y={ym} m: black real, grey k=0, orange k=4 (x: -1.5..+3 km from crest)", fill=(0, 0, 0))
        prof.save(f"{out}/d1_profiles_{name}{SUF}.png")

    # coefficient curves: are the target's coefficients inside the neighbours' spread?
    img = Image.new("RGB", (1200, 800), "white")
    dd = ImageDraw.Draw(img)
    for j, (name, (c, cb, rr)) in enumerate(coeff_plot.items()):
        for k in range(c.shape[1]):
            ox, oy = (k % 2) * 600, (j * 2 + k // 2) * 200 if False else ((k // 2) * 200 + j * 400)
            lo, hi = np.percentile(cb[:, k], [2, 98])
            span = max(abs(lo), abs(hi), np.abs(c[:, k]).max()) * 1.1
            def py(v):
                return oy + 100 - v / span * 90
            dd.rectangle([ox + 10, py(hi), ox + 590, py(lo)], fill=(220, 230, 245))
            dd.line([(ox + 10 + i * 580 / len(c), py(v)) for i, v in enumerate(c[:, k])], fill=(200, 40, 0), width=2)
            dd.text((ox + 15, oy + 5), f"{name.upper()} coefficient {k + 1} along y (S->N right to left); band = neighbours' 2-98 %", fill=(0, 0, 0))
    img.save(f"{out}/d1_coeffs{SUF}.png")

    with open(f"{out}/d1_numbers{SUF}.json", "w") as f:
        json.dump(numbers, f, indent=1)
    print(json.dumps(numbers, indent=1))


SUF = ""
if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[3] == "nogap":
        # 9.4-11.0 km north of the ring's south edge = strip rows (16000-11000)/20 .. (16000-9400)/20
        GAP, SUF = (250, 330), "_nogap"
    main(sys.argv[1], sys.argv[2])
