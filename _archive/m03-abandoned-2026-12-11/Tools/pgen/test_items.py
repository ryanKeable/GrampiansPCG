"""The composition rule's checks (COMPOSITION.md): locality per item, and item modules don't import
each other. Run from Tools/: ../.pgen-venv/Scripts/python.exe -m pgen.test_items
"""

import ast
from pathlib import Path

import numpy as np

from . import crest, dips, streams, sweep, valley
from .shape import F
from .valley import Dials

SEEDS = (42, 101, 202, 303)
ITEMS = ("crest", "dips", "sweep", "valley")
SHARED = {"shape", "streams"}


def terms(seed: int, dials: Dials) -> tuple[F, F, F]:
    """(the sweep's term, the peaks' term, the dips' term), as generate() puts them together."""
    ln = crest.line(seed)
    vl = valley.line(seed, dials)

    def ridge(v: F) -> F:
        out: F = ln.trend(v) - ln.B
        return out

    zs = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0]
    return zs, crest.peaks(ln), dips.term(seed, ln.xc, ln.pk)[0]


def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F, F]:
    """The terms with one stream renumbered to an unused number."""
    old = streams.STREAMS[name]
    streams.STREAMS[name] = 1000
    try:
        return terms(seed, dials)
    finally:
        streams.STREAMS[name] = old


def test_locality() -> None:
    """A changed stream or dial moves its own item's term and its dependents' only. The sweep
    reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
    east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
    move the sweep only. The dips read the crest line's positions only, so crest.section,
    crest.peak_east, the valley line and the Dials leave them be; dip.place moves them alone."""
    for seed in SEEDS:
        d = Dials()
        s0, p0, d0 = terms(seed, d)
        s1, p1, d1 = with_stream("crest.section", seed, d)
        assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
        assert not np.array_equal(s0, s1), seed
        s1, p1, d1 = with_stream("crest.peak_east", seed, d)
        assert np.array_equal(s0, s1) and np.array_equal(d0, d1), seed
        assert not np.array_equal(p0, p1), seed
        for s1, p1, d1 in (
            with_stream("valley.line", seed, d),
            terms(seed, Dials(base_south=360.0, base_north=300.0)),
        ):
            assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
            assert not np.array_equal(s0, s1), seed
        s1, p1, d1 = with_stream("dip.place", seed, d)
        assert np.array_equal(s0, s1) and np.array_equal(p0, p1), seed
        assert not np.array_equal(d0, d1), seed


def test_imports() -> None:
    """Item modules import only the shared modules of the package, never another item."""
    for item in ITEMS:
        tree = ast.parse((Path(__file__).parent / f"{item}.py").read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.level > 0:
                names = {node.module} if node.module else {a.name for a in node.names}
                assert names <= SHARED, (item, names)
            absolute = [a.name for a in node.names] if isinstance(node, ast.Import) else []
            if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                absolute = [node.module]
            assert not any(n.split(".")[0] == "pgen" for n in absolute), (item, absolute)


if __name__ == "__main__":
    test_locality()
    test_imports()
    print("locality and imports: pass on Seeds", *SEEDS)
