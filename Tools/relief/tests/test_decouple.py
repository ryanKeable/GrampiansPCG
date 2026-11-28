"""Guards for the A2 baseline (2026-11-28): face dials move only the face (valley frame decouple), and the Seed 42 heightfield
is byte-identical to the signed-off run a2_final."""
import hashlib
import platform
from dataclasses import replace

import numpy as np
import pytest

from relief import generator, macro

R20 = macro.GrampiansRecipe(seed=42, cell_m=20.0)
FACES = [dict(scarp_steepness_deg=30.0, scarp_lower_deg=26.0, bench_height_share=0.5),   # L1
         dict(scarp_steepness_deg=40.0, scarp_lower_deg=28.0, bench_height_share=0.65)]  # a steep two-tier face


@pytest.mark.fast
def test_face_dials_do_not_move_outliers_or_thalweg():
    a, b = (macro._structure(replace(R20, **f)) for f in FACES)
    assert not np.array_equal(a["er"], b["er"]), "the face settings should differ"
    assert np.array_equal(a["hills"], b["hills"])
    assert np.array_equal(a["dx"], b["dx"])


A2_FINAL_PNG = "caf793c80589695e29499561c4a64939836199b16375a355afd316c1171ded49"   # data/relief_out/a2_final/seed_42/heightfield_16bit.png


# shortcut: pinned to this machine's platform and numpy (requirements.txt); same Seed on other machines is unverified (CLAUDE.md)
@pytest.mark.skipif(platform.system() != "Windows" or np.__version__ != "2.5.5", reason="hash pinned on the author's machine only")
def test_seed42_heightfield_matches_a2_final(tmp_path):
    r = macro.GrampiansRecipe()
    z, _ = generator.hybrid_parts(r)
    generator.export(r, z, tmp_path)
    assert hashlib.sha256((tmp_path / "heightfield_16bit.png").read_bytes()).hexdigest() == A2_FINAL_PNG
