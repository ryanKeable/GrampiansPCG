"""Revising round 2 (2026-11-23): fix 6 dials as one dict, so later fixes add on top. From Tools/, PYTHONPATH=.: python gen/out/fix7_base.py checks it rebuilds fix6_hill_z.npy."""
import sys
sys.path.insert(0, "gen/out")
import fix5_gate as fg

P = ((1900, 740), (1500, 937), (1100, 778), (700, 759), (300, 647), (-100, 602), (-500, 634), (-900, 510), (-1300, 487), (-1700, 612))
FIX6 = {**fg.FIX4F, "min_relief_m": 0, "crest_heights": P, "west_lobe_m": 150, "west_lobe_len_m": 1000, "dip_shape": 2.4,
        "dip_shape_trend_per_km": -0.8, "plain_drop_m": 30, "plain_fall_north_m_per_km": 0, "west_lobe_ramp_m": 1200,
        "hill_x_m": 3640, "hill_y_m": 2000, "hill_tail": 1.25}


def make(**extra):
    from dataclasses import replace
    from relief import generator as g, steps
    r = replace(g.C3_PRESET, seed=42, **{**FIX6, **extra})
    return steps.north_up(r, g.generate(r))


if __name__ == "__main__":
    import numpy as np
    z = make()
    ref = np.load("gen/out/fix6_hill_z.npy")
    print("max diff vs fix6_hill_z.npy:", float(np.abs(z.astype(np.float32) - ref).max()))
