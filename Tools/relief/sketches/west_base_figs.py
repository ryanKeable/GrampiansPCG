"""Figures for the west-base-level explainer. Run from Tools/ with Tools/.venv python. Macro only (no quilt), FLANK_EASE_MIN = 1.0."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, ".")
from relief import macro as M, visual_audit as VA

M.FLANK_EASE_MIN = 1.0
OUT = "../Resources/Docs/Visuals/"
D = np.arange(-60, 76)            # 20 m cells from crest: -1200 m west .. +1500 m east


def to20(z):
    zn = np.flipud(z); n = (zn.shape[0] // 2) * 2
    return zn[:n, :n].reshape(n // 2, 2, n // 2, 2).mean(axis=(1, 3))


def section(z, f=None):
    """Median absolute height along D per third, crest-aligned. Returns {third: (h, floor or None)}."""
    rows, cols = VA.crest(z); N = z.shape[0]; out = {}
    for name, lo, hi in (("North", 0, N // 3), ("Middle", N // 3, 2 * N // 3), ("South", 2 * N // 3, N)):
        k = (rows >= lo) & (rows < hi)
        rr, cc = rows[k], cols[k]
        def med(a):
            v = np.full((len(rr), len(D)), np.nan)
            for i, (r, c) in enumerate(zip(rr, cc)):
                j = c + D; ok = (j >= 0) & (j < N); v[i, ok] = a[r, j[ok]]
            return np.nanmedian(v, axis=0)
        out[name] = (med(z), med(f) if f is not None else None)
    return out


c3 = VA.windows20(("C3",))["C3"]
r42 = M.GrampiansRecipe(seed=42, cell_m=10.0)
S = M._structure(r42); m, n = M._margin(r42), M.nodes(r42); cr = (slice(m, m + n), slice(m, m + n))
z42, f42 = to20(M.macro(r42)), to20(S["floor"][cr])
e42 = VA.to20(VA.load_seed("data/relief_out/form2_try2", 42))
sc3, s42, se42 = section(c3), section(z42, f42), section(e42)

# ---------- Figure 1: crest-aligned cross-sections, real heights ----------
fig, ax = plt.subplots(1, 3, figsize=(17, 4.8), sharey=True)
x = D * 20
for a, k in zip(ax, sc3):
    a.plot(x, sc3[k][0], "k", lw=2.5, label="C3")
    a.plot(x, se42[k][0], color="tab:orange", lw=2, label="Seed 42 export (form2_try2)")
    a.plot(x, s42[k][1], color="tab:orange", lw=1.2, ls=":", label="Seed 42 model floor (macro 'floor')")
    lw, le = np.nanmin(sc3[k][0][x < 0]), np.nanmin(sc3[k][0][x > 0])
    a.axhline(lw, color="k", lw=0.6, ls="--")
    gw = np.nanmin(se42[k][0][x < 0]) - lw
    a.annotate(f"Seed 42 west bottom\n{gw:.0f} m above C3's", (-1100, np.nanmin(se42[k][0][x < 0])), (-1150, 720), arrowprops=dict(arrowstyle="->"), fontsize=9)
    a.set_title(f"{k} third, median across-range line"); a.set_xlabel("distance from crest (m)   west <-  -> east"); a.grid(alpha=0.3)
    a.axvline(0, color="0.5", lw=0.8)
ax[0].set_ylabel("height (m)"); ax[0].legend(loc="upper right", fontsize=8)
fig.suptitle("C3 falls to the same low ground on both sides; the Seeds' west side stops on a raised floor (dotted)")
fig.tight_layout(); fig.savefig(OUT + "m03-west-base-sections.png", dpi=105)

# ---------- Figure 2: lowest ground west vs east, all Seeds ----------
rows = [("C3", c3)]
for s in (42, 101, 202, 303):
    rows.append((f"Seed {s}", to20(M.macro(M.GrampiansRecipe(seed=s, cell_m=10.0)))))
fig, ax = plt.subplots(1, 3, figsize=(14, 3.8), sharex=True)
for t, (a, third) in enumerate(zip(ax, ("North", "Middle", "South"))):
    for i, (lab, z) in enumerate(rows):
        rr, cc = VA.crest(z); N = z.shape[0]; k = (rr >= t * N // 3) & (rr < (t + 1) * N // 3) & (cc >= 50)
        w = np.median([z[r, :c].min() for r, c in zip(rr[k], cc[k])]); e = np.median([z[r, c:].min() for r, c in zip(rr[k], cc[k])])
        a.plot([e, w], [i, i], color="0.6", lw=2)
        a.plot(e, i, "o", color="tab:blue"); a.plot(w, i, "s", color="tab:red")
        a.text(max(w, e) + 6, i, f"{w - e:+.0f} m", va="center", fontsize=9)
    a.set_yticks(range(len(rows))); a.set_yticklabels([l for l, _ in rows]); a.invert_yaxis()
    a.set_title(f"{third} third"); a.set_xlabel("lowest ground (m), median per line"); a.set_xlim(290, 540); a.grid(alpha=0.3)
ax[0].plot([], [], "o", color="tab:blue", label="east"); ax[0].plot([], [], "s", color="tab:red", label="west"); ax[0].legend(fontsize=8, loc="upper right")
fig.suptitle("Lowest ground west vs east of the crest. C3: 0-20 m apart. Seeds (macro, ease off): 74-156 m apart")
fig.tight_layout(); fig.savefig(OUT + "m03-west-base-lowest.png", dpi=105)

# ---------- Figure 3: schematic, today vs proposed ----------
T = lambda d: np.tan(np.radians(d))
fig, ax = plt.subplots(2, 1, figsize=(12, 7.5), sharex=True)
xw = np.arange(-2000, 1, 10.0); xe = np.arange(0, 2001, 10.0)
east = lambda base, top: np.maximum(top - np.where(xe < 300, xe * T(30), 300 * T(30) + (xe - 300) * T(8)), base)
# today: floor rises west from the east thalweg to a plinth; dip slope lands on it (numbers: Seed 42 middle third)
plinth, base, top = 442, 326, 661
a = ax[0]
dip = top - (top - plinth) * (1 - (1 + xw / 1495).clip(0) ** 1.3)
a.fill_between(xw, np.full_like(xw, 250), plinth, color="#d9c6a0", label="raised floor (macro 'floor': rises west from the east thalweg)")
a.plot(xw, dip, "tab:orange", lw=2.5); a.plot(xe, east(base, top), "tab:orange", lw=2.5)
a.axhline(base, color="tab:blue", ls="--", lw=1); a.text(1300, base + 6, "east valley floor (the only base level)", color="tab:blue", fontsize=9)
a.annotate("", (-1700, plinth), (-1700, base), arrowprops=dict(arrowstyle="<->", color="tab:red"))
a.text(-1680, (plinth + base) / 2, f"{plinth - base} m too high", color="tab:red", fontsize=10)
a.set_title("TODAY (Seed 42, middle third): the dip slope falls only to a raised floor, so the west side is short and gentle")
a.legend(loc="upper right", fontsize=8)
# proposed
a = ax[1]
wb = 330
prop = np.maximum(top - np.where(-xw < 200, -xw * T(27), 200 * T(27) + (-xw - 200) * T(16)), wb)
a.fill_between(xw, np.full_like(xw, 250), wb, color="#cfe3c4", label="NEW: west lowland at about the east valley's height (C3: within 0-20 m)")
a.plot(xw, prop, "tab:green", lw=2.5); a.plot(xe, east(base, top), "k", lw=2.5)
a.axhline(base, color="tab:blue", ls="--", lw=1)
a.annotate("steep top 0-200 m, 20-28 deg\n(gentler in the south)", (-100, top - 30), (-900, top + 30), arrowprops=dict(arrowstyle="->"), fontsize=9)
a.annotate("dip slope 16-17 deg (10.5 south)", (-600, top - 200 * T(27) - 400 * T(16)), (-1500, 560), arrowprops=dict(arrowstyle="->"), fontsize=9)
a.annotate("west foot about 1.0-1.3 km from the crest", (-1050, wb), (-1950, 400), arrowprops=dict(arrowstyle="->"), fontsize=9)
a.set_title("PROPOSED: the range falls to low ground on BOTH sides; the west slope gets the full height, so it is steeper near the top")
a.legend(loc="upper right", fontsize=8)
for a in ax:
    a.set_ylim(250, 760); a.grid(alpha=0.25); a.set_ylabel("height (m)"); a.plot([0], [top], "k^", ms=9)
ax[1].set_xlabel("distance from crest (m), west <- -> east   (schematic; heights from Seed 42 middle third and C3)")
fig.tight_layout(); fig.savefig(OUT + "m03-west-base-schematic.png", dpi=105)
print("ok")
