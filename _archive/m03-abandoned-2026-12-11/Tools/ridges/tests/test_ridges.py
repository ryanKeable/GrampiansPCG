import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "landforms"))
import numpy as np

import measure as m
from ridges.model import Params, crop, draw_ridges
from ridges.traced import TracedParams, c3_lines, draw, load_c3, trace_lines


def test_seed_gives_same_field_twice():
    a, b = draw_ridges(Params()), draw_ridges(Params())
    assert np.array_equal(a, b)
    assert not np.array_equal(a, draw_ridges(Params(seed=7)))


def test_drawn_ridges_have_requested_strike():
    for strike in (4.7, 20.0):
        # plunge off too: the south fall of crests and floors tilts the structure-tensor reading by about 3 deg
        p = Params(strike_deg=strike, wiggle_m=0, crest_wobble_m=0, gaps=0, noise_m=0, crest_fall_m_per_km=0, floor_fall_m_per_km=0)
        z = np.flipud(crop(p, draw_ridges(p)))           # checker wants row 0 = north
        measured = (m.across_bearing(z) - 90 + 90) % 180 - 90  # as measure.measure_window
        assert abs(measured - strike) < 1.5, (strike, measured)


def test_c3_lines_come_out_the_same_twice():
    a, b = trace_lines(load_c3()), trace_lines(load_c3())
    assert len(a) == len(b) > 0
    for la, lb in zip(a, b):
        for k in ("rows", "cols", "heights", "west_w", "west_z", "east_w", "east_z", "west_s", "east_s"):
            assert np.array_equal(la[k], lb[k]), k
    y = np.linspace(0, 3980, 50)
    sa, sb = c3_lines(1000.0), c3_lines(1000.0)
    assert all(np.array_equal(x["x"](y), z["x"](y)) and np.array_equal(x["h"](y), z["h"](y)) for x, z in zip(sa, sb))


def test_traced_seed_42_gives_same_field_twice():
    lines = c3_lines(1000.0)
    a, b = draw(TracedParams(), lines), draw(TracedParams(), lines)
    assert np.array_equal(a, b)
    assert not np.array_equal(a, draw(TracedParams(seed=7), lines))
