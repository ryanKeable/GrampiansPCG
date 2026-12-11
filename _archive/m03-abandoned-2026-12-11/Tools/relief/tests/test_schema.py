import numpy as np
import pytest

from relief import schema as S

# Rows are diagnostics; a row stays because C3 has the form, so no test asks a row to fail the old fields
# (autopsy RC7, 2026-11-21). Which fields fail which row is still written to separation.md.


@pytest.fixture(scope="module")
def sep():
    res, _ = S.separation()  # about 25 s: four fields, every row
    return res


def test_c3_passes_every_row(sep):
    assert [k for k, r in sep["C3"].items() if not r["pass"]] == []


def test_geomorphon_distance_beats_iteration_10(sep):
    for r in S.GEOM_RADII:
        k = f"geomorphon_distance_r{r}"
        assert sep["iteration 10"][k]["value"] > 2.5 * sep["C3"][k]["hi"]


@pytest.mark.fast
def test_geomorphon_classes_on_simple_shapes():
    y, x = np.mgrid[-30:31, -30:31] * 20.0
    cone = 500 - np.hypot(x, y) * 0.5
    g = S.geomorphons(cone, 10)
    assert S.GEOM_NAMES[g[30, 30]] == "peak"
    assert S.GEOM_NAMES[S.geomorphons(-cone, 10)[30, 30]] == "pit"
    plane = S.geomorphons(x * 0.3, 10)
    assert S.GEOM_NAMES[plane[30, 30]] == "slope"
    assert S.GEOM_NAMES[S.geomorphons(np.zeros((61, 61)), 10)[30, 30]] == "flat"


def test_same_field_same_numbers(sep):
    z = S.reference_fields()["noise"]  # rebuilt from the seed, then scored again
    again = S.check(z)
    assert {k: v["value"] for k, v in again.items()} == pytest.approx({k: v["value"] for k, v in sep["noise"].items()}, nan_ok=True)


@pytest.mark.fast
def test_directional_measures_on_simple_shapes():
    y, x = np.mgrid[0:150, 0:150] * 20.0                       # row 0 north, 3 km
    ridge = 600 - np.abs(x - 1500) * 0.3                        # one straight N-S ridge, copied along strike
    copy = S.directional_rows(ridge + 0.01 * np.sin(y / 97) * x / 30)
    assert copy["profile_repeat_2000m"] > 0.99 and copy["anisotropy_100m"] > 50
    plunge = ridge + (2999 - y) * 0.1 - 300                    # crest falls 100 m per km to the south
    r = S.crest_rows(plunge)
    assert abs(r["crest_fall_m_per_km"] - 100) < 1 and abs(r["crest_bend_deg"]) < 1
    noisy = S.noise_field(ridge, seed=3)
    assert S.directional_rows(noisy)["profile_repeat_2000m"] < 0.5
