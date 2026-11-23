"""Spacing check (author, 2026-11-19, after the network-first research): before building a branching method, measure on C3
and on the eroded iteration 7 how far apart the valleys are along the ridge, how they branch, and how long the slopes are.
Research: Resources/Docs/Research/m03-terrain-modelling-2026-11-11--network-first-terrain.md (Perron et al. 2009: valley
spacing set by stream cutting against creep; unbranched evenly spaced valleys on slopes only a few spacings long).
Straightness (author, 2026-11-19): share of channel steps that carry on in the same grid direction as the step before.
Run with Tools/ as the working directory, after traced_erode 7: .venv/Scripts/python.exe -m ridges.spacing_check [eroded folders]
Writes Tools/data/ridges_out/spacing_check/.
"""
import json
import sys
from dataclasses import replace

import matplotlib.pyplot as plt
import numpy as np
from landlab import RasterModelGrid
from landlab.components import FlowAccumulator
from scipy import ndimage
from scipy.signal import find_peaks

from .model import CELL
from .run import OUT
from .traced import N, TracedParams, cliff_top, draw_profile, load_c3, north_up, profile_line, trace_lines
from . import pictures as pic

CHANNEL_M2 = 20_000.0   # PLACEHOLDER: a cell is a channel when at least 0.02 km2 (50 cells) drains through it
VALLEY_PROM_M = 5.0     # PLACEHOLDER: a valley along an along-ridge line is a low point at least 5 m below its neighbours
DETREND_M = 300.0       # along-ridge heights minus their own 300 m Gaussian smooth: keeps spacings below about 1 km
BANDS = {"west dip slope": (-1000, -200), "east face": (100, 500), "east lowland": (700, 2000)}   # m east of the cliff top


def cliff_cols(c3):
    return ndimage.gaussian_filter1d(cliff_top(c3, 0.5).astype(float), 10)   # per north-up row, smoothed over 200 m


def along_ridge(z, cl, off_m):
    """Heights along a line off_m east of the cliff top, north to south, minus their own smooth."""
    rows = np.arange(N, dtype=float)
    s = ndimage.map_coordinates(z, [rows, cl + off_m / CELL], order=1, mode="nearest")
    return s - ndimage.gaussian_filter1d(s, DETREND_M / CELL, mode="nearest")


def spacing(z, cl, band):
    """Mean valley spacing (m) from counted low points, and the averaged spectrum of the along-ridge heights."""
    counts, spec = [], 0.0
    for off in range(band[0], band[1] + 1, 100):
        res = along_ridge(z, cl, off)
        counts.append(len(find_peaks(-res, prominence=VALLEY_PROM_M, distance=3)[0]))
        spec = spec + np.abs(np.fft.rfft(res * np.hanning(N))) ** 2
    freq = np.fft.rfftfreq(N, CELL)
    ok = (freq > 1 / 1000) & (freq < 1 / 60)
    peak = 1 / freq[ok][np.argmax(spec[ok])]
    return {"spacing_counted_m": float(N * CELL / max(np.mean(counts), 1e-9)), "spectrum_peak_m": float(peak),
            "valleys_per_line": float(np.mean(counts))}, (1 / freq[ok], spec[ok] / spec[ok].sum())


def strahler(zn):
    """Channels on a D8 flow network and their Strahler orders. zn north-up; returns north-up order grid (0 = not channel)."""
    g = RasterModelGrid((N, N), xy_spacing=CELL)
    z = g.add_field("topographic__elevation", np.flipud(zn).astype(float).ravel(), at="node")
    FlowAccumulator(g, flow_director="D8", depression_finder="DepressionFinderAndRouter").run_one_step()
    area, rcv = g.at_node["drainage_area"], g.at_node["flow__receiver_node"]
    stack = g.at_node["flow__upstream_node_order"]
    ch = (area >= CHANNEL_M2) & g.core_nodes_mask if hasattr(g, "core_nodes_mask") else area >= CHANNEL_M2
    order, mx, cnt = np.zeros(z.size, int), np.zeros(z.size, int), np.zeros(z.size, int)
    for n in stack[::-1]:                       # upstream first
        if not ch[n]:
            continue
        order[n] = 1 if mx[n] == 0 else mx[n] + (cnt[n] >= 2)
        r = rcv[n]
        if r != n and ch[r]:
            if order[n] > mx[r]:
                mx[r], cnt[r] = order[n], 1
            elif order[n] == mx[r]:
                cnt[r] += 1
    ends = ch & ((rcv == np.arange(z.size)) | ~ch[rcv] | (order[rcv] != order))   # each stream ends once
    streams = {int(k): int(((order == k) & ends).sum()) for k in range(1, order.max() + 1)}
    density = ch.sum() * CELL / 1000 / ((N * CELL / 1000) ** 2)
    step = rcv - np.arange(z.size)                        # grid direction of each node's step downstream
    nxt = ch & (rcv != np.arange(z.size)) & ch[rcv] & (rcv[rcv] != rcv)
    persist = float((step[nxt] == step[rcv[nxt]]).mean())
    return np.flipud(order.reshape(N, N)), streams, float(density), persist


def main(eroded=("traced_7_erosion",)):
    c3 = load_c3()
    p = replace(TracedParams(), profile=True, knot_m=500)
    smooth7 = north_up(p, draw_profile(p, profile_line(c3, p)))
    cl = cliff_cols(c3)
    fields = {"C3": c3, "iteration 7, smooth": smooth7}
    for f in eroded:   # already cropped to the Patch
        fields[f] = np.flipud(np.load(OUT / f / "z_eroded.npy"))[1:, :N]
    res, spectra, orders = {}, {}, {}
    for name, z in fields.items():
        res[name], spectra[name] = {}, {}
        for b, rng in BANDS.items():
            res[name][b], spectra[name][b] = spacing(z, cl, rng)
        orders[name], st, dd, persist = strahler(z)
        res[name]["straight_share"] = persist
        bif = [round(st[k] / st[k + 1], 2) for k in st if k + 1 in st and st[k + 1]]
        res[name]["streams_by_order"], res[name]["bifurcation_ratios"], res[name]["channel_km_per_km2"] = st, bif, dd
    main_line = max(trace_lines(c3), key=lambda L: len(L["rows"]))
    res["C3 slope length from crest to foot (median, m)"] = {"west": float(np.median(main_line["west_w"])),
                                                              "east": float(np.median(main_line["east_w"]))}
    # Perron et al. 2009 length scale for our erosion settings: Lc = (D / K)^(1 / (2m + 1)); unverified formula, see research doc
    lc = {k: (0.0025 / kk) ** (1 / 2.0) for k, kk in (("soft", 3.5e-6), ("hard band", 3.5e-6 * 0.25))}
    res["erosion length scale Lc (m), unverified formula"] = lc
    res["Perron spacing 6.4 to 12.7 Lc (m), soft rock"] = [6.4 * lc["soft"], 12.7 * lc["soft"]]
    res["placeholders"] = {"CHANNEL_M2": CHANNEL_M2, "VALLEY_PROM_M": VALLEY_PROM_M, "DETREND_M": DETREND_M, "BANDS_m": BANDS}
    folder = OUT / "spacing_check"
    folder.mkdir(exist_ok=True)
    (folder / "result.json").write_text(json.dumps(res, indent=1))

    shown = ["C3"] + list(eroded)[:3]
    fig, ax = plt.subplots(2, 2, figsize=(4.8, 4.8), constrained_layout=True)
    fig.suptitle("Spacing check: channels coloured by branch size (pale small, dark large)", fontsize=7)
    for a, name in zip(ax.ravel(), shown):
        pic.shade(a, np.flipud(fields[name]), f"{name}: straight {res[name]['straight_share']:.0%}")
        o = np.flipud(orders[name]).astype(float)
        a.imshow(np.ma.masked_equal(o, 0), origin="lower", cmap="plasma_r", vmin=0.5, vmax=max(o.max(), 4) + 0.5,
                 extent=[0, (N - 1) * CELL, 0, (N - 1) * CELL], interpolation="nearest")
        a.plot(cl * CELL, (N - 1 - np.arange(N)) * CELL, color="tab:cyan", lw=0.6)
    for a in ax.ravel()[len(shown):]:
        a.axis("off")
    print(pic._save(fig, folder, "1_spacing"))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(tuple(sys.argv[1:]) or ("traced_7_erosion",))
