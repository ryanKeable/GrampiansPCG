"""Recipe: check a recipe, then resolve its dials to one number each. Builds no grid.

A recipe is {"seed": int, "dials": {group: {name: setting}}}. Only "dials" is checked against
Resources/Schemas/terrain. resolve() draws only through the rng it is given (rng.uniform, for range dials).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "Resources" / "Schemas" / "terrain"

GROUPS = ("squeeze", "dome", "folding", "granite", "startsurface", "erosion", "uplift", "finish", "run")
# The flat dial names the sim reads (contract in the python-sim card). resolve() returns exactly these
# for a recipe that resolves; dome.position/radius/height are not dials.
DIAL_NAMES = (
    "bearing", "intensity", "layerThickness", "foldAmplitude", "foldWavelength", "graniteShare", "count",
    "noiseAmplitude", "ringWidth", "rainfall", "kCap", "kBase", "diffusivity", "upliftRate",
    "alongRidgeNoise", "criticalSlope", "outwashGradientCap", "screeAmount", "loopCount", "timeStep",
)


class RecipeError(Exception):
    pass


def load(path):
    return json.loads(Path(path).read_text("utf-8"))


def _group_props(group):
    if group not in GROUPS:
        raise RecipeError(f"unknown dial group {group!r}")
    return json.loads((SCHEMA_DIR / f"{group}.schema.json").read_text("utf-8"))["properties"]


def validate(recipe):
    import jsonschema
    from referencing import Registry, Resource
    from referencing.jsonschema import DRAFT202012

    if not isinstance(recipe, dict) or set(recipe) != {"seed", "dials"}:
        raise RecipeError('recipe must have exactly the keys "seed" and "dials"')
    if not isinstance(recipe["seed"], int) or isinstance(recipe["seed"], bool) or recipe["seed"] < 0:
        raise RecipeError("seed must be a whole number, 0 or more")

    # Refs in the schema files are relative to SCHEMA_DIR; map each back to its file.
    prefix = SCHEMA_DIR.as_uri() + "/"

    def retrieve(uri):
        text = (SCHEMA_DIR / uri.removeprefix(prefix)).read_text("utf-8")
        return Resource.from_contents(json.loads(text), default_specification=DRAFT202012)

    schema = json.loads((SCHEMA_DIR / "terrain-parameters.schema.json").read_text("utf-8"))
    schema["$id"] = prefix + "terrain-parameters.schema.json"
    v = jsonschema.Draft202012Validator(schema, registry=Registry(retrieve=retrieve))
    errs = sorted(v.iter_errors(recipe["dials"]), key=lambda e: list(e.absolute_path))
    if errs:
        raise RecipeError("dials fail the schema:\n" + "\n".join(
            f"  dials/{'/'.join(map(str, e.absolute_path))}: {e.message}" for e in errs))


def _one(where, s, default, rng):
    """One setting to one number. unset -> the schema default, or refuse if there is none."""
    if s["mode"] == "unset":
        if default is None or default["mode"] == "unset":
            raise RecipeError(f"dial {where} is unset and has no researched default; give it a value")
        s = default
    if s["mode"] == "range":
        if not s["min"] <= s["value"] <= s["max"] or s["min"] >= s["max"]:
            raise RecipeError(f"dial {where}: need min < max and min <= value <= max")
        return float(rng.uniform(s["min"], s["max"]))
    return float(s["value"])


def resolve(recipe, rng):
    """The flat dials dict {name: float}. rng is the Seed generator; it is used only for range dials."""
    out = {}
    for group, dials in recipe["dials"].items():
        props = _group_props(group)
        for name, s in dials.items():
            if name not in props:
                raise RecipeError(f"dial {group}.{name} is not in the schema")
            out[name] = _one(f"{group}.{name}", s, props[name].get("default"), rng)
    # dials the recipe leaves out: schema default, or refuse
    for group in GROUPS:
        props = _group_props(group)
        for name in props:
            if name in DIAL_NAMES and name not in out:
                out[name] = _one(f"{group}.{name}", {"mode": "unset"}, props[name].get("default"), rng)
    return out
