import numpy as np
import pytest

from relief import batch as B
from relief import erosion as ero
from relief import legacy_generator as gen

pytestmark = pytest.mark.fast


def test_preview_cell_swap_is_undone_even_on_error():
    before = gen.CELL, gen.CORE, ero.CELL, ero.DIST.copy()
    with pytest.raises(RuntimeError):
        with B.cell_size(40.0):
            assert (gen.CELL, gen.CORE, ero.CELL) == (40.0, 101, 40.0) and np.isclose(ero.DIST[1], 40.0)
            raise RuntimeError
    assert (gen.CELL, gen.CORE, ero.CELL) == before[:3] and np.array_equal(ero.DIST, before[3])


def test_parse_variants_and_seeds():
    name, v, seeds, pv = B._parse(["b1", "--preview", "--seeds", "42,1337", "base:", "x:detail_m=25.0,detail_octaves=3"])
    assert (name, seeds, pv) == ("b1", (42, 1337), True)
    assert v == {"base": {}, "x": {"detail_m": 25.0, "detail_octaves": 3}}
