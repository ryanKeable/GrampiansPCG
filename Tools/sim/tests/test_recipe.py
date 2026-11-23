"""Tests for Tools/sim/recipe.py. Run: Tools/.venv/Scripts/python.exe Tools/sim/tests/test_recipe.py"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # Tools/sim
sys.path.insert(0, str(HERE.parents[1]))  # Tools

import numpy as np  # noqa: E402

import recipe as R  # noqa: E402

RECIPES = HERE.parent / "recipes"
SEEDS = ["seed42.json", "seed1337.json", "seed2026.json"]


class RngOnlyUniform:
    """Stands in for the Seed rng. Any call other than uniform fails the test."""

    def __init__(self):
        self.calls = 0

    def uniform(self, lo, hi):
        self.calls += 1
        return (lo + hi) / 2

    def __getattr__(self, name):
        raise AssertionError(f"resolve used rng.{name}; only rng.uniform is allowed")


def base_recipe():
    return R.load(RECIPES / "seed42.json")


def set_dial(rec, group, name, setting):
    rec["dials"][group][name] = setting


def expect_error(fn, *needles):
    try:
        fn()
    except R.RecipeError as e:
        for n in needles:
            assert n in str(e), f"error {e!r} does not name {n!r}"
        return str(e)
    raise AssertionError("expected RecipeError, none raised")


def check_1_good_recipes():
    for name in SEEDS:
        R.validate(R.load(RECIPES / name))
    print("1 ok: validate accepts", ", ".join(SEEDS))


def check_2_bad_recipes():
    msg = expect_error(lambda: R.validate(R.load(RECIPES / "bad.json")), "dials/squeeze/bearing")
    print("2a ok: bad.json rejected:", msg.splitlines()[1].strip())

    for seed in (1.5, 42.0, True, -1, "42"):
        rec = base_recipe()
        rec["seed"] = seed
        expect_error(lambda: R.validate(rec), "seed")
    print("2b ok: non-integer, negative, bool and string seeds rejected")

    rec = base_recipe()
    rec["note"] = "extra"
    expect_error(lambda: R.validate(rec), "exactly the keys")
    print("2c ok: extra top-level key rejected")


def check_3_resolve_modes():
    rec = base_recipe()
    # pinned gives its value
    d = R.resolve(rec, np.random.default_rng(1))
    assert d["layerThickness"] == 450.0 and d["loopCount"] == 20.0

    # range: inside min..max, and the same Seed gives the same value
    a = R.resolve(rec, np.random.default_rng(7))["bearing"]
    b = R.resolve(rec, np.random.default_rng(7))["bearing"]
    c = R.resolve(rec, np.random.default_rng(8))["bearing"]
    assert 53.4 <= a <= 73.4, a
    assert a == b, (a, b)
    assert a != c, "different seeds gave the same bearing"
    print(f"3a ok: pinned value kept; range bearing {a:.3f} in [53.4, 73.4], same seed same value")

    # unset with a schema default: erosion.kCap default is 1e-8
    rec = base_recipe()
    set_dial(rec, "erosion", "kCap", {"mode": "unset"})
    assert R.resolve(rec, np.random.default_rng(1))["kCap"] == 1e-8
    print("3b ok: unset kCap takes schema default 1e-8")

    # unset with no default: squeeze.bearing has none
    rec = base_recipe()
    set_dial(rec, "squeeze", "bearing", {"mode": "unset"})
    expect_error(lambda: R.resolve(rec, np.random.default_rng(1)), "squeeze.bearing")
    print("3c ok: unset bearing with no default raises RecipeError naming squeeze.bearing")

    # range with min > value
    rec = base_recipe()
    set_dial(rec, "squeeze", "bearing", {"mode": "range", "value": 50, "min": 60, "max": 70})
    expect_error(lambda: R.resolve(rec, np.random.default_rng(1)), "squeeze.bearing")
    print("3d ok: range with value below min raises RecipeError")


def check_4_flat_dials():
    for name in SEEDS:
        d = R.resolve(R.load(RECIPES / name), np.random.default_rng(0))
        assert set(d) == set(R.DIAL_NAMES), (set(d) ^ set(R.DIAL_NAMES))
        assert len(d) == 20
        assert all(type(v) is float for v in d.values()), {k: type(v) for k, v in d.items()}
    print("4 ok: each seed recipe resolves to exactly the 20 contract dials, all float")


def check_4b_omitted_groups_filled():
    rec = base_recipe()
    del rec["dials"]["dome"]
    del rec["dials"]["granite"]
    d = R.resolve(rec, np.random.default_rng(0))
    assert set(d) == set(R.DIAL_NAMES)
    assert d["count"] == 0.0 and d["graniteShare"] == 0.0
    print("4b ok: dials a recipe omits (dome, granite) are filled from schema defaults")
    # folding.foldWavelength has no schema default, so omitting the folding group must refuse
    rec = base_recipe()
    del rec["dials"]["folding"]
    expect_error(lambda: R.resolve(rec, np.random.default_rng(0)), "folding.foldWavelength")
    print("4c ok: omitted folding group refuses (foldWavelength has no default)")


def check_5_only_rng_uniform():
    src = Path(R.__file__).read_text("utf-8")
    assert "random" not in src, "recipe.py mentions random"
    rng = RngOnlyUniform()
    d = R.resolve(base_recipe(), rng)
    assert rng.calls == 1, rng.calls  # only bearing is a range dial in seed42
    assert len(d) == 20
    print("5 ok: recipe.py has no 'random'; resolve calls only rng.uniform (1 call, the range dial)")


if __name__ == "__main__":
    check_1_good_recipes()
    check_2_bad_recipes()
    check_3_resolve_modes()
    check_4_flat_dials()
    check_4b_omitted_groups_filled()
    check_5_only_rng_uniform()
    print("ALL PASS")
