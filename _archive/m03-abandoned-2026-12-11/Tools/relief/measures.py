"""Measure layer, skeleton tier: wraps the frozen audit code, copies none of it. Grids are 20 m, row 0 = north, column 0 = west."""
import numpy as np
from relief import visual_audit as VA

# A line counts for west/east lowest ground only if its crest has 1 km (50 cells) of ground to the west; gate.EDGE (100 m)
# is too short for that, and west_base_figs figure 2 used 50.
WEST_MIN_CELLS = 50
THIRDS = ("north", "middle", "south")


def crest(z20):
    """The one main-crest picker for new code: returns (rows, cols) or None. It tracks the line from the middle outward
    (visual_audit.crest), so it does not jump 300 m west on Seed 42's south third as a per-row maximum does."""
    return VA.crest(z20)


def seed_grid(folder, seed):
    """A Seed export as a 20 m grid in the same frame as visual_audit.windows20 (north-up, row 0 = north)."""
    return VA.to20(VA.load_seed(folder, seed))


def skeleton(z20):
    """Per latitude third: crest height, lowest ground west and east of the crest (medians over lines), and west minus east.
    No crest, or a third with no qualifying line, gives None values (a fail), never NaN in the JSON (review F7)."""
    blank = {"crest_height_m": None, "lowest_west_m": None, "lowest_east_m": None, "west_minus_east_m": None, "n_lines": 0}
    found = crest(z20)
    if found is None:
        return {name: dict(blank) for name in THIRDS}
    rows, cols = found
    n = z20.shape[0]
    out = {}
    for t, name in enumerate(THIRDS):
        k = (rows >= t * n // 3) & (rows < (t + 1) * n // 3) & (cols >= WEST_MIN_CELLS)
        if not k.any():
            out[name] = dict(blank)
            continue
        r, c = rows[k], cols[k]
        west = float(np.median([z20[i, :j].min() for i, j in zip(r, c)]))
        east = float(np.median([z20[i, j:].min() for i, j in zip(r, c)]))
        out[name] = {"crest_height_m": float(np.median(z20[r, c])), "lowest_west_m": west, "lowest_east_m": east,
                     "west_minus_east_m": west - east, "n_lines": int(k.sum())}
    return out
