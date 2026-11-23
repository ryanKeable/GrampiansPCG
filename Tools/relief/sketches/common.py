"""Throwaway sketch harness (card --procgen-relief--methods-plan). Not the generator: sketches patch generator functions inside a `with patched(...)`
block, so generator.py stays unchanged until the plan is approved. Pictures: C3 crop | Seed 42 now | Seed 42 sketch (C3 preset) | moved layout sketch.
Run a sketch: Tools/.venv/Scripts/python.exe -m relief.sketches.<name>   (from Tools/)."""
import contextlib
from dataclasses import replace

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .. import forms as f
from .. import generator as g
from .. import steps as s

OUT = g.TOOLS.parent / "Resources" / "Docs" / "Visuals" / "m03-methods"
C, N = s.C, s.N
PRESET = g.Recipe()                                                       # C3 preset: today's dials, swing_tips = C3's
SEEDED = replace(PRESET, swing_tips=())                                   # Seed 42, swings drawn by the Seed (Q3 default)
MOVED = replace(PRESET, swing_tips=(), crest_bearing_deg=30.0, crest_x_m=1100.0)   # Q2 moved layout: bearing 30 deg; 1100 keeps face + floor in (Q6)


@contextlib.contextmanager
def patched(**fns):
    """Swap generator functions by name for the block."""
    old = {k: getattr(g, k) for k in fns}
    for k, v in fns.items():
        setattr(g, k, v)
    try:
        yield
    finally:
        for k, v in old.items():
            setattr(g, k, v)


def step5(r, **fns):
    """North-up 200 x 200 step-5 field (before erosion) for recipe r with generator functions swapped."""
    with patched(**fns):
        return s.north_up(r, g.generate(r))


def sheet(name, box, show, caption, sketch_fns, extra=None, moved_box=None, preset=PRESET, moved=MOVED):
    """C3 crop | Seed 42 now | sketch on the C3 preset | sketch on the moved layout (whole Patch unless moved_box). Returns the fields."""
    z3, zn = s.c3(), step5(PRESET)
    zp, zm = step5(preset, **sketch_fns), step5(moved, **sketch_fns)
    if extra:
        zp, zm = extra(zp, preset), extra(zm, moved)
    m = [f.marks(z) for z in (z3, zn, zp, zm)]
    full = (0, N * C, 0, N * C)
    boxes = (box, box, box, moved_box or full)
    titles = ("C3", "Seed 42 now", "Sketch, C3 preset", "Sketch, moved (30 deg)")
    fig, axs = plt.subplots(1, 4, figsize=(9.6, 3.2), dpi=100)
    for ax, z, mm, b, t in zip(axs, (z3, zn, zp, zm), m, boxes, titles):
        f.panel(ax, z, mm, b, show, t)
    fig.suptitle(caption, fontsize=7, y=0.995)
    fig.subplots_adjust(0.005, 0.005, 0.995, 0.9, 0.03)
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.jpg", pil_kwargs={"quality": 70})
    plt.close(fig)
    return z3, zn, zp, zm


def kink(z, lo=200, hi=3200):
    """Largest sideways crest step (m) over 300 m of ridge, read on the tracer's crest inside lo..hi m north."""
    cr = s.crest(z) * C
    w = (s.NORTH > lo) & (s.NORTH < hi)
    return float(np.abs(cr - np.roll(cr, 15))[w][15:].max())
