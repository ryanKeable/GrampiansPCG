"""Export contract (audit rank 5): contract block present, constants agree, the L-marker lands where the contract says."""
import json
from dataclasses import replace

import numpy as np
from PIL import Image

from relief import contract as c, generator as g, macro


def _r():
    return replace(macro.GrampiansRecipe(), seed=42, cell_m=20.0)


def test_contract_block_and_constants(tmp_path):
    assert c.HMAX_M == g.HMAX_M
    r = _r()
    g.export(r, np.full((201, 201), 300.0), tmp_path)
    meta = json.loads((tmp_path / "heightfield.json").read_text())
    assert meta["contract"]["png_row0"].startswith("south") and meta["contract"]["samples"] == 201
    for k in ("unreal", "hmax_m"):
        assert k in meta
    assert "masks" not in meta and "row0" not in meta and "masks" in meta["contract"]
    assert meta["unreal"]["texture_patch_coverage_cm"] == [201 * 2000.0] * 2


def test_marker_is_where_the_contract_predicts(tmp_path):
    r = _r()
    c.write_marker_export(r, np.full((201, 201), 300.0), tmp_path)
    h = np.asarray(Image.open(tmp_path / "heightfield_16bit.png"))
    rows, cols = np.nonzero(h > h.min())
    # row = y / cell (row 0 south), col = x / cell (col 0 west)
    assert rows.min() == 3500 // 20 and rows.max() == (3500 + 400) // 20
    assert cols.min() == 1000 // 20 and cols.max() == (1000 + 200) // 20
    arm_col, foot_row = 1000 // 20 + 1, 3500 // 20 + 1
    assert (h[:, arm_col] > h.min()).sum() > (h[foot_row, :] > h.min()).sum()       # arm (north) longer than foot (east)
    top = 3900 // 20
    assert h[top, 1000 // 20 + 1] > h.min() and h[top, 1000 // 20 + 6] == h.min()   # at the north end only the arm remains: foot is at the south
