"""Run one recipe: Tools/.venv/Scripts/python.exe Tools/sim/run.py <recipe.json> [--out DIR]
Exit 0 ok, 2 recipe refused (before any simulation step)."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sim


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe", type=Path)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    out = a.out or sim.ROOT / "Tools" / "data" / "sim_out" / a.recipe.stem
    try:
        rep, _ = sim.run_recipe(a.recipe, out)
    except sim.RecipeError as e:
        print(f"RECIPE REFUSED: {e}", file=sys.stderr)
        return 2
    print(f"ok {out}  grid {rep['grid_cells']} -> {rep['cropped_cells']}, steps {rep['loop_count']}, {rep['run_seconds']} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
