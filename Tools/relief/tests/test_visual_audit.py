"""Audit of the visual audit (relief/visual_audit.py): real windows pass, each negative control fails the check aimed at its fault (or the
check is marked unsound in visual_audit.json), the measures are deterministic, and visual_audit.json is frozen by sha256 once the
orchestrator fills FROZEN_SHA."""
import numpy as np
import pytest

from relief import visual_audit as va

FROZEN_SHA = "00583c1a009cb1824bbd1af233174eeb27d286634dbd3a8b41ccde871620394a"   # frozen 2026-11-24 after reviewer PASS


@pytest.fixture(scope="module")
def w10():
    from gen import common as cm
    return cm.load_windows(("C2", "C3", "C4", "C5", "C6"))


@pytest.fixture(scope="module")
def win(w10):
    return {k: va._blocks(w, 2) for k, w in w10.items()}


@pytest.fixture(scope="module")
def bands():
    return va.load()


@pytest.fixture(scope="module")
def results(win, bands):
    return {n: va.check(va.measure_full(*zz), bands) for n, zz in va.controls(win).items()}


def test_json_matches_code(bands):
    """visual_audit.json is what build() gives today (so the frozen file and the code cannot drift apart)."""
    assert va._clean(va.build()) == bands


def test_real_windows_pass(win, w10, bands):
    for w, z in win.items():
        for k, (v, ok) in va.check(va.measure_full(z, np.flipud(w10[w])), bands).items():
            real = bands["checks"][k]["c3"] if w == "C3" else bands["checks"][k]["real"][w]
            if real in ("not-applicable", None) or ok is None:
                continue
            if isinstance(real, str):        # "fails: not found": a held window with the scarp but not this feature fails, like a Seed
                assert ok is False, (w, k, v)
                continue
            assert ok, (w, k, v)


def test_info_only_not_judged(bands, results):
    for k, c in bands["checks"].items():
        if c["info_only"]:
            assert all(r[k][1] is None for r in results.values()), k


@pytest.mark.parametrize("k", list(va.AIMED))
def test_aimed_control_fails(bands, results, k):
    c = bands["checks"][k]
    if c["info_only"]:
        pytest.skip(f"{k}: info_only in visual_audit.json")
    assert not c["unsound"], k                 # an unsound judged check is a failure, not a skip
    assert any(results[n][k][1] is False for n in va.AIMED[k] if n in results), k


@pytest.mark.parametrize("name", ["flat", "tilted", "fbm"])
def test_generic_controls_fail_something(results, name):
    assert any(ok is False for _, ok in results[name].values()), name


def test_deterministic(win):
    a, b = va.measure(win["C3"]), va.measure(win["C3"].copy())  # field values are covered by test_json_matches_code
    assert np.array_equal(np.array(a["profile"]), np.array(b["profile"]), equal_nan=True)
    assert all((a[k] == b[k]) or (a[k] != a[k] and b[k] != b[k]) for k in a if k != "profile")


def test_prominence():
    x, y = va._xy()
    z = 300 + 50 * np.exp(-((x - 1000) ** 2 + (y - 2000) ** 2) / 2e4) + 20 * np.exp(-((x - 3000) ** 2 + (y - 2000) ** 2) / 2e4)
    inner = np.pad(np.ones((198, 198), bool), 1)          # region off the window edge: closed summits only
    p = va.prominent_peaks(z, inner, 35.0)
    assert len(p) == 1 and abs(p[0][2] - 50) < 1
    assert len(va.prominent_peaks(z, inner, 15.0)) == 2
    ramp = z + np.clip(x - 3400, 0, None) * 0.5                 # an upland rising to the east edge: its footprint touches the edge
    assert len(va.prominent_peaks(ramp, np.ones(z.shape, bool), 15.0)) == 2


def test_reviewer_controls(results):
    """Reviewer's controls: the terrace C3 fails the re-steepening check, mirrored C3 fails the signed bow, a bench-free straight
    scarp passes the re-steepening check."""
    assert results["c3_terrace"]["1b_resteepen_deg"][1] is False
    assert results["c3_mirrored"]["5b_bow_m"][1] is False
    assert results["bowed_west_250"]["5b_bow_m"][1] is False
    assert results["straight"]["1b_resteepen_deg"][1] is True


def test_strike_bow_on_synthetic():
    b, w = va.strike_bow(va.cuesta(va.plain_scarp, bearing=7.8))
    assert abs(b - 7.8) < 1.0 and abs(w) < 60, (b, w)
    b, w = va.strike_bow(va.cuesta(va.plain_scarp, bow_m=400.0))
    assert -450 < w < -300, w                  # east bulge negative
    b, w = va.strike_bow(va.cuesta(va.plain_scarp, bow_m=-400.0))
    assert 300 < w < 450, w


def test_masks_injectable():
    z4 = np.flipud(np.kron(va.cuesta(va.plain_scarp), np.ones((5, 5))))
    z4 = np.pad(z4, ((0, 1), (0, 1)), mode="edge")
    called = []

    def fake(z, cell):
        called.append(cell)
        return np.zeros(z.shape + (3,)), np.zeros(z.shape + (3,))
    r = va.audit_masks(z4, 4.0, fake)
    assert called == [4.0] and r["cliff_cover_pct"] == 0 and r["rim_continuity"] == 0


def test_frozen():
    if FROZEN_SHA is None:
        pytest.skip("not frozen yet")
    assert va.sha256() == FROZEN_SHA
