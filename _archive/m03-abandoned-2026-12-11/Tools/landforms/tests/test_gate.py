"""Two-part gate (Phase 1, ARCHITECTURE.md §4): rotation sign, controls rejected, orientation-free Part A, frozen files unchanged."""
import hashlib
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy import ndimage

import gate as G
import measure as m

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/
from gen import common as cm, score as sc  # noqa: E402

# sha256 of the frozen measure files; a change goes back through the Phase 1 gate (ARCHITECTURE.md §4).
FROZEN = {G.GATE: "0cedc4867e07331f1723b9d493f65cd1fdbc5592943527cdc101f8c868335ad3",
          sc.REF: "9e8f211ff5120b3f1d2a406446a7fa266b48948807c8bf0b00e7562fbb847008"}


@pytest.mark.parametrize("across", [30, 60, 120, 150])
def test_strike_frame_turns_the_ridges_north_south(across):
    r, c = np.mgrid[:200, :200] * 20.0
    z = 100 * np.sin(2 * np.pi * (c * np.sin(np.radians(across)) - r * np.cos(np.radians(across))) / 800)
    assert abs(m.across_bearing(G.strike_frame(z)) - 90) < 2


@pytest.fixture(scope="module")
def bands():
    return G.load()


@pytest.fixture(scope="module")
def c3_10():
    return cm.load_windows(("C3",))["C3"]


def test_controls_each_fail_two_part_b_rows(bands, c3_10):
    fields = {k: cm.to20(v) for k, v in cm.controls(c3_10).items()}
    fields["flat grid"] = np.full((200, 200), 500.0)
    for name, z in fields.items():
        fails = [k for k, (_, ok) in G.check(G.measure(z), bands, ("B",))["B"].items() if not ok]
        assert len(fails) >= 2, (name, fails)


@pytest.mark.parametrize("turn", ["rotated 30", "flipped"])
def test_part_a_ignores_orientation(bands, c3_10, turn):
    z = cm.to20(ndimage.rotate(c3_10, 30, reshape=False, order=3, mode="reflect")) if turn == "rotated 30" else cm.to20(c3_10)[:, ::-1]
    fails = [k for k, (_, ok) in G.check(G.measure(z), bands, ("A",))["A"].items() if not ok]
    assert not fails, fails


@pytest.mark.parametrize("path", list(FROZEN), ids=lambda p: p.name)
def test_frozen_measure_files_are_unchanged(path):
    if FROZEN[path] is None:
        pytest.skip("hash not recorded yet (set at the freeze)")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == FROZEN[path]
