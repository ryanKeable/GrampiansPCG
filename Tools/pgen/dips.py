"""Layer 3, item 1: the dip-slope valleys (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`).

Each valley is one soft hollow: broad, with a rounded cross-section, heading at a saddle of the
crest line and running west about square to the crest, with its own turn off square (splay), one
slow snake, a length and a depth, fading out westward. Heads closer than 250 m are thinned out.
It reads the crest line for positions only (its x per row and the peaks' y) and never a height
(COMPOSITION.md): its depth is its own draw.
"""

from typing import Any

import numpy as np

from .shape import SIZE, F, X, Y
from .streams import stream

GAP = 250.0  # m, the least gap between heads (04's check c: C3's gaps are 220-1520 m)


def term(seed: int, xc: F, pk: F) -> tuple[F, dict[str, Any]]:
    """The valleys' term (zero or negative, m) and the drawn values."""
    p = np.sort(pk)
    heads = (p[1:] + p[:-1]) / 2  # the saddles: half-way between neighbouring peaks
    heads = heads[(heads > -400) & (heads < SIZE + 400)]
    r = stream(seed, "dip.place")
    n = len(heads)
    depth = r.uniform(
        30, 60, n
    )  # m (try 2: read as C3 is, try 1's 25-50 came out 23-41 against 36)
    width = r.uniform(100, 160, n)  # m, the cross-section's sigma at the head
    length = r.uniform(600, 1600, n)  # m (try 3: 1000-2500 read 800-1000 long, C3 reads 600)
    splay = r.uniform(-0.2, 0.8, n)  # m north per m west (C3 reads 0-0.66, p10-p90)
    amp = r.uniform(50, 150, n)  # m, the snake
    wave = r.uniform(900, 2000, n)  # m
    phase = r.uniform(0, 2 * np.pi, n)
    keep = np.ones(n, bool)
    for i in range(1, n):
        last = heads[:i][keep[:i]]
        keep[i] = not len(last) or heads[i] - last[-1] >= GAP
    t = np.maximum(xc[:, None] - X[None, :], 0.0)  # m west of the crest
    cuts = []
    for k in np.flatnonzero(keep):
        yc = heads[k] + splay[k] * t + amp[k] * np.sin(2 * np.pi * t / wave[k] + phase[k])
        yc -= amp[k] * np.sin(phase[k])  # the head stays at its saddle
        w = width[k] * (1 + 0.5 * t / length[k])
        head = 1 - np.exp(-0.5 * (t / 150.0) ** 2)  # no cut east of the crest; full 300 m west
        fade = np.exp(-((t / length[k]) ** 2))
        cuts.append(depth[k] * head * fade * np.exp(-0.5 * ((Y[:, None] - yc) / w) ** 2))
    if not cuts:
        return np.zeros((len(Y), len(X))), {"dip_heads_y": []}
    # Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
    c = np.array(cuts)
    z: F = -5.0 * np.log(np.exp(c / 5.0).sum(axis=0) - (len(cuts) - 1))
    info = {
        "dip_heads_y": heads[keep].round().tolist(),
        "dip_depth_m": depth[keep].round(1).tolist(),
        "dip_length_m": length[keep].round().tolist(),
        "dip_splay": splay[keep].round(2).tolist(),
    }
    return z, info
