import json

import numpy as np
import pytest
from scipy import ndimage

import c3
import check
import measure as m


@pytest.fixture(scope="module")
def c3_z():
    return c3.load_c3()


def test_crest_tracing_finds_synthetic_ridges():
    x = np.arange(200) * 20.0
    z = np.tile(200 * np.sin(2 * np.pi * x / 1000), (200, 1))  # north-south ridges, 1 km apart
    crests, _ = m.trace_crests(z, 90)
    assert len(crests) >= 3
    assert 0.5 < np.median([c["scarp_deg"] / c["dip_deg"] for c in crests]) < 2  # symmetric ridge


def test_lopsided_ridge_has_asymmetry():
    x = np.arange(200) * 20.0 % 1000  # sawtooth: gentle rise westward to east, steep drop east of crest
    z = np.tile(np.where(x < 800, x * 0.3, (1000 - x) * 1.2), (200, 1))
    crests, _ = m.trace_crests(z, 90)
    assert crests and np.median([c["scarp_deg"] / c["dip_deg"] for c in crests]) > 2


def test_facing_stats_lopsided():
    x = np.arange(200) * 20.0 % 1000  # gentle west-facing rise, steep east-facing drop
    z = np.tile(np.where(x < 800, x * 0.3, (1000 - x) * 1.2), (200, 1))
    assert m.across_bearing(z) == pytest.approx(90)
    s = m.facing_stats(z, 90)
    assert s["asymmetry"] > 2 and s["with_dip_area_percent"] > s["against_dip_area_percent"]


def test_band_spacing_synthetic():
    z = np.tile(100 * np.sin(2 * np.pi * np.arange(150) * 20.0 / 1000), (150, 1))
    assert m.band_spacing(z) == pytest.approx(1000, rel=0.1)


def test_axial_diff():
    assert m.axial_diff_deg([90, 270, 90], 0) == pytest.approx(90)
    assert m.axial_diff_deg([0, 180], 0) == pytest.approx(0)


def test_c3_passes_every_attribute(c3_z):  # requirement 3
    _, result = check.check_field(c3_z, "c3_selfcheck")
    assert result and all(result.values()), {k: v for k, v in result.items() if not v}


def test_schema_has_every_first_slice_attribute():  # requirement 2
    schema = json.loads(check.SCHEMA.read_text())
    got = {k for e in schema["properties"]["attributes"]["properties"].values() for k in e["properties"]}
    assert got == set(m.WHOLE) | set(m.INSTANCE)


def _bad_fields(c3_z):
    rng = np.random.default_rng(0)
    noise = ndimage.gaussian_filter(rng.standard_normal(c3_z.shape), 8)
    smooth = (noise - noise.mean()) / noise.std() * c3_z.std() + c3_z.mean()  # same height spread as C3
    return {"flat": np.full(c3_z.shape, c3_z.mean()), "smoothed_noise": smooth}


@pytest.mark.parametrize("name", ["flat", "smoothed_noise"])
def test_bad_input_fails_e1_and_e2(c3_z, name):  # requirement 4
    summary, result = check.check_field(_bad_fields(c3_z)[name], f"bad_{name}")
    failed = {el: [k for k in d if not result[k]] for el, d in summary["attributes"].items()}
    print(name, failed)
    assert failed["E1"] and failed["E2"]
