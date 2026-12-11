"""Dead-code check (comparison step, part C). Read-only on Tools/: generates Seed 42 with the frozen route C engine in memory
(macro + quilt + hybrid finishing, no export) and records every function called from a Tools/ module outside relief/.
Method: wrap every function of each loaded non-relief Tools module with a call counter.
Question: does code from failed methods (route A: forces, erosion, ridges; route B: gen/score, landforms) feed the generated heights?
Usage: Tools/.venv/Scripts/python.exe dead_code_trace.py <Tools dir> <out.json>
"""
import json
import sys
import time
from collections import Counter
from dataclasses import replace
from pathlib import Path

tools = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(tools))
calls = Counter()


def is_tools_non_relief(mod):
    f = getattr(mod, "__file__", None)
    if not f:
        return False
    p = Path(f).resolve()
    try:
        rel = p.relative_to(tools)
    except ValueError:
        return False
    return rel.parts[0] not in ("relief", ".venv")


def wrap_module(mod):
    """Count calls to every plain function defined in a Tools/ module outside relief/ (cheaper than sys.setprofile)."""
    for name, fn in list(vars(mod).items()):
        if callable(fn) and getattr(fn, "__module__", None) == mod.__name__ and hasattr(fn, "__code__"):
            key = f"{mod.__name__}.{name}"

            def w(*a, _fn=fn, _key=key, **k):
                calls[_key] += 1
                return _fn(*a, **k)
            setattr(mod, name, w)


from relief import generator, macro, quilt  # noqa: E402

pre = [m for m in list(sys.modules.values()) if is_tools_non_relief(m)]
for m in pre:
    wrap_module(m)
# names relief modules imported by value (from X import f) must be re-pointed too
for rm in (macro, quilt, generator):
    for name, obj in list(vars(rm).items()):
        mod = sys.modules.get(getattr(obj, "__module__", "") or "")
        if mod is not None and mod in pre and hasattr(mod, name):
            setattr(rm, name, getattr(mod, name))
t = time.time()
z = generator.hybrid(replace(macro.GrampiansRecipe(), seed=42))
loaded = sorted(m.__name__ for m in list(sys.modules.values()) if is_tools_non_relief(m))
res = {"seconds": round(time.time() - t, 1), "z_shape": list(z.shape), "z_range_m": [float(z.min()), float(z.max())],
       "tools_modules_outside_relief_loaded": loaded, "loaded_before_generation": sorted(m.__name__ for m in pre),
       "calls_outside_relief": dict(calls.most_common()),
       "note": "functions imported lazily inside relief functions (from gen import common) are counted only if loaded before generation"}
json.dump(res, open(sys.argv[2], "w"), indent=1)
print(json.dumps(res, indent=1))
