import dataclasses
import pytest
from relief import generator, macro, run

pytestmark = pytest.mark.fast


def test_parse_dial_const_tuple():
    d, c = run.parse(["dip_deg=30", "saddle_spacing_m=(300.0, 900.0)", "FLANK_EASE_MIN=1.5"])
    assert d == {"dip_deg": 30, "saddle_spacing_m": (300.0, 900.0)} and c == {"FLANK_EASE_MIN": 1.5}


@pytest.mark.parametrize("bad", ["nope=1", "NOPE_X=1", "dip_deg", "STAMP_AMP_M=1"])
def test_parse_refuses(bad):
    from relief import quilt
    if bad.startswith("STAMP"):  # a real quilt-only constant
        name = next(k for k in vars(quilt) if k.isupper() and not hasattr(macro, k) and not hasattr(generator, k))
        bad = f"{name}=1"
    with pytest.raises(SystemExit):
        run.parse([bad])


def test_overrides_reach_main(monkeypatch):
    seen = {}
    monkeypatch.setattr(generator, "main", lambda seeds, r0, out: seen.update(r0=r0, out=out))
    monkeypatch.setattr(macro, "FLANK_EASE_MIN", macro.FLANK_EASE_MIN)  # restores after the test
    monkeypatch.setattr(run.visual_audit, "main", lambda a: (_ for _ in ()).throw(RuntimeError("stop")))
    with pytest.raises(RuntimeError):
        run.main(["t", "dip_deg=31", "FLANK_EASE_MIN=2.0"])
    assert seen["r0"].dip_deg == 31 and macro.FLANK_EASE_MIN == 2.0 and seen["out"].name == "t"
    assert dataclasses.replace(seen["r0"], dip_deg=macro.GrampiansRecipe().dip_deg) == macro.GrampiansRecipe()
