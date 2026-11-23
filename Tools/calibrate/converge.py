"""Step-count convergence: run best_so_far_recipe at several step counts (same total run length), compare to the finest.

Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/converge.py [--selfcheck]
Rule (author, 2026-11-19): row converges at n when |stat(n)-stat(finest)| / tolerance <= 0.5 (tolerance = tune.py's, from
tuning.json); texture rows: |log2(tex(n)/tex(finest))| <= 0.5. Adds 400 steps if 100 vs 200 fail the rule.
Reads only tuning.json for real values (via tune.py); never check.json.
"""
import json
import math
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tune

LIMIT = 0.5
OUT = tune.ROOT / "Tools" / "data" / "sim_out" / "converge"
RECIPE = Path(__file__).resolve().parent / "best_so_far_recipe.json"


def scalar_gap(a, b, tol):
    return abs(a - b) / tol


def texture_gap(a, b):
    return abs(math.log2(a / b))


def run(n, total):
    d = OUT / f"n{n}"
    d.mkdir(parents=True, exist_ok=True)
    r = json.loads(RECIPE.read_text("utf-8"))
    r["dials"]["run"]["loopCount"] = {"mode": "pinned", "value": n}
    r["dials"]["run"]["timeStep"] = {"mode": "pinned", "value": total / n}
    (d / "recipe.in.json").write_text(json.dumps(r, indent=2), "utf-8")
    t = time.time()
    p = subprocess.run([str(tune.PY), str(tune.ROOT / "Tools" / "sim" / "run.py"), str(d / "recipe.in.json"), "--out", str(d)],
                       capture_output=True, text=True)
    (d / "run.log").write_text(p.stdout + p.stderr, "utf-8")
    if p.returncode:
        raise SystemExit(f"n={n} failed: {p.stderr[-400:]}")
    return time.time() - t


def run_all(ns, total):
    with ThreadPoolExecutor(max_workers=len(ns)) as ex:
        return dict(zip(ns, ex.map(lambda n: run(n, total), ns)))


def rows_for(n, real, rt):
    d = OUT / f"n{n}"
    return tune.evaluate(d / "stats.json", real, rt, d / "heightfield.tif")


def gaps(rows_n, rows_f):
    out = []
    for a, b in zip(rows_n, rows_f):
        out.append(texture_gap(a["sim"], b["sim"]) if "sim_over_real" in a else scalar_gap(a["sim"], b["sim"], a["tol"]))
    return out


def table(ns, ref, real, rt):
    rf = rows_for(ref, real, rt)
    g = {n: gaps(rows_for(n, real, rt), rf) for n in ns if n != ref}
    print(f"gap/tolerance vs {ref} steps (pass if <= {LIMIT})")
    print(f"{'row':<34}" + "".join(f"{n:>12}" for n in g))
    for i, row in enumerate(rf):
        print(f"{row['stat']:<34}" + "".join(f"{g[n][i]:>7.3f} {'ok' if g[n][i] <= LIMIT else 'FAIL':<4}" for n in g))
    return {n: all(x <= LIMIT for x in g[n]) for n in g}


def selfcheck():
    assert scalar_gap(5, 5, 1) == 0 and scalar_gap(5, 5, 1) <= LIMIT
    assert texture_gap(3, 3) == 0
    assert texture_gap(2, 1) == 1.0 and texture_gap(2, 1) > LIMIT
    print("selfcheck ok")


def main():
    selfcheck()
    if "--selfcheck" in sys.argv:
        return
    r = json.loads(RECIPE.read_text("utf-8"))["dials"]["run"]
    total = r["loopCount"]["value"] * r["timeStep"]["value"]
    real_stats = json.loads(tune.TUNING.read_text("utf-8"))["stats"]
    real, rt = tune.relative_heights(real_stats), real_stats["texture_power"]
    ns = [20, 50, 100, 200]
    times = run_all(ns, total)
    ok = table(ns, 200, real, rt)
    if not (ok[100]):
        ns.append(400)
        times.update(run_all([400], total))
        print("100 vs 200 differ by more than the rule: 400 run added, finest = 400")
        ok = table(ns, 400, real, rt)
    ref = ns[-1]
    good = [n for n in sorted(ok) if ok[n]]
    print(f"wall times (s): {({n: round(t) for n, t in times.items()})}")
    print(f"CHOICE: {good[0]} steps (timestep {total / good[0]:g} yr)" if good else f"NOT CONVERGED by {ref} steps")


if __name__ == "__main__":
    main()
