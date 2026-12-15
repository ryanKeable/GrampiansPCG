"""Step 1 of ticket 15: chi (chi-z) on C3's dip-slope streams. Own code (numpy only).

Region: DEM rows 3400-4200, cols 2500-3300 (10 m), wide enough to hold the whole dip-slope
catchments of C3 and the plain they drain to. Outlets: channel cells where a stream leaves
C3 westwards across col 2800 (C3's west edge, at the foot of the dip slope) with area >= 0.1 km^2.
"""
import json

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load, priority_fill, d8, accumulate

CELL = 10.0
R0, R1, C0, C1 = 3400, 4200, 2500, 3300
C3R, C3C = (3600, 4000), (2800, 3200)
ACRIT = 1e4          # m^2, channel threshold for the chi-z plot
AOUT = 1e5           # m^2, smallest basin taken
A0 = 1.0


def main():
    z = load()[R0:R1, C0:C1]
    h, w = z.shape
    f = priority_fill(z)
    rec = d8(f, CELL)
    A = accumulate(f, rec, CELL)
    np.savez_compressed("../out/chi_flow.npz", f=f, rec=rec, A=A)
    rr, cc = np.divmod(np.arange(h * w), w)
    dist = np.hypot(rr - rr[rec], cc - cc[rec]) * CELL
    # outlets: in C3 rows, cell at col 2800 (local) whose receiver is west of it
    lc = C3C[0] - C0
    outs = []
    for r in range(C3R[0] - R0, C3R[1] - R0):
        i = r * w + lc
        if A[i] >= AOUT and cc[rec[i]] < lc:
            outs.append(i)
    # donors
    order = np.argsort(f.ravel(), kind="stable")  # low to high: receivers before donors
    basin = np.full(h * w, -1)
    chi = {}
    res = {}
    for b, o in enumerate(outs):
        basin[o] = b
    for i in order:
        j = rec[i]
        if j != i and basin[j] >= 0 and basin[i] < 0 and cc[i] >= lc:
            basin[i] = basin[j]

    def chi_for(theta):
        X = np.zeros(h * w)
        for i in order:
            j = rec[i]
            if basin[i] >= 0 and i not in outs_set:
                X[i] = X[j] + (A0 / A[i]) ** theta * dist[i]
        return X

    outs_set = set(outs)
    zf = z.ravel()
    ch = (basin >= 0) & (A >= ACRIT)
    # collinearity score over theta: scatter of z about a per-basin line, and how well all
    # basins share one line (normalised by elevation range)
    scores = {}
    for th in np.round(np.arange(0.2, 0.85, 0.05), 2):
        X = chi_for(th)
        tot = 0.0
        for b in range(len(outs)):
            m = ch & (basin == b)
            if m.sum() < 20:
                continue
            p = np.polyfit(X[m], zf[m], 1)
            tot += np.sum((zf[m] - np.polyval(p, X[m])) ** 2)
        scores[float(th)] = tot
    best = min(scores, key=scores.get)
    for th in (0.45, best):
        X = chi_for(th)
        chi[th] = X
        per = []
        for b in range(len(outs)):
            m = ch & (basin == b)
            if m.sum() < 20:
                continue
            p = np.polyfit(X[m], zf[m], 1)
            pred = np.polyval(p, X[m])
            r2 = 1 - np.sum((zf[m] - pred) ** 2) / np.sum((zf[m] - zf[m].mean()) ** 2)
            per.append(dict(basin=b, row=int(outs[b] // w + R0), n=int(m.sum()),
                            area_km2=float(A[outs[b]] / 1e6), ksn=float(p[0]), r2=float(r2),
                            rms_m=float(np.sqrt(np.mean((zf[m] - pred) ** 2))),
                            relief_m=float(zf[m].max() - zf[m].min())))
        res[th] = per
    json.dump(dict(scores=scores, best_theta=best, outlets=len(outs),
                   per_basin={str(k): v for k, v in res.items()}),
              open("../out/chi_stats.json", "w"), indent=1)
    np.savez_compressed("../out/chi_fields.npz", basin=basin, chi045=chi[0.45], chibest=chi[best],
                        best=best, outs=np.array(outs))

    # plot: chi-z for theta 0.45 and best, each basin its own colour; plus map of basins
    fig, axs = plt.subplots(1, 3, figsize=(20, 7))
    cmap = plt.get_cmap("tab20")
    for k, th in enumerate((0.45, best)):
        ax = axs[k]
        X = chi[th]
        for b in range(len(outs)):
            m = ch & (basin == b)
            if m.sum() < 20:
                continue
            ax.plot(X[m], zf[m], ".", ms=1.2, color=cmap(b % 20))
        ax.set_xlabel(f"chi (m), theta = {th}, A0 = 1 m^2")
        ax.set_ylabel("elevation (m)")
        ax.set_title(f"C3 dip-slope streams, chi-z, theta = {th}\n(all channel cells with A >= {ACRIT:.0e} m^2)")
    ax = axs[2]
    from common import hillshade
    ax.imshow(hillshade(z, CELL), cmap="gray", extent=[C0, C1, R1, R0])
    bm = np.ma.masked_less(basin.reshape(h, w), 0)
    ax.imshow(bm % 20, cmap="tab20", alpha=0.45, extent=[C0, C1, R1, R0], vmin=0, vmax=19)
    chm = np.ma.masked_where(~ch.reshape(h, w), np.ones((h, w)))
    ax.imshow(chm, cmap="autumn", extent=[C0, C1, R1, R0], interpolation="nearest")
    ax.add_patch(plt.Rectangle((C3C[0], C3R[0]), 400, 400, fill=False, ec="r"))
    ax.set_title("basins (colours) and channels (A >= 1e4 m^2), C3 box red")
    fig.tight_layout()
    fig.savefig("../out/chi_z.png", dpi=80)
    print("outlets", len(outs), "best theta", best)
    for th in (0.45, best):
        for p in res[th]:
            print(th, p)


if __name__ == "__main__":
    main()
