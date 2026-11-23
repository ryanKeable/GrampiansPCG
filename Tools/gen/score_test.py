"""Test the score before any search (fresh-start brief, step 2): every old failed heightmap must score worse than every real
window C2-C6. Two failures (common.HELD_OUT) were held out of every design choice. Controls are reported, not gated.
    Tools/.venv/Scripts/python.exe -m gen.score_test
"""
import json

from gen import common as cm
from gen import score as sc


def main():
    ref = sc.load_ref()
    wins = cm.load_windows()
    rows = [(n, "real", sc.score_measured(ref["windows"][n], ref)) for n in cm.WINDOWS]
    rows += [(n, "failure, held out" if n in cm.HELD_OUT else "failure", sc.score(z, ref)) for n, z in cm.load_failures().items()]
    rows += [(n, "control", sc.score(z, ref)) for n, z in cm.controls(wins["C3"]).items()]
    print(f"{'field':20s} {'kind':18s} {'total':>6s} {'texture':>7s} {'layout':>6s} {'form':>6s}")
    for n, k, s in sorted(rows, key=lambda r: r[2]["total"]):
        print(f"{n:20s} {k:18s} {s['total']:6.2f} {s['texture']:7.2f} {s['layout']:6.2f} {s['form']:6.2f}")
    worst_real = max(s["total"] for _, k, s in rows if k == "real")
    best_fail = min(s["total"] for _, k, s in rows if k.startswith("failure"))
    ok = best_fail > worst_real
    print(f"\nworst real {worst_real:.2f}, best failure {best_fail:.2f}, margin {best_fail - worst_real:+.2f} -> {'PASS' if ok else 'FAIL'}")
    (cm.GEN / "out").mkdir(exist_ok=True)
    (cm.GEN / "out" / "score_test.json").write_text(json.dumps({n: s for n, _, s in rows}, indent=1, default=float))
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
