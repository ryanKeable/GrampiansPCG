"""Diff two stats JSONs: Tools/.venv/Scripts/python.exe Tools/sim/compare.py <real.json> <sim.json>
Lists every scalar statistic as real | sim | gap. Array statistics (hypsometry bins, area_share) are not compared;
the scalar hypsometric_integral stands for the hypsometry. A scalar present in only one file is printed as missing."""
import json
import sys


def flat(d, p=""):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from flat(v, f"{p}{k}.")
        elif isinstance(v, (int, float)):
            yield p + k, v


def main(a, b):
    ra = dict(flat(json.load(open(a))["stats"]))
    rb = dict(flat(json.load(open(b))["stats"]))
    print(f"{'statistic':<46}{'real':>12}{'sim':>12}{'gap':>12}")
    for k in dict.fromkeys([*ra, *rb]):
        if k in ra and k in rb:
            print(f"{k:<46}{ra[k]:>12.4g}{rb[k]:>12.4g}{rb[k] - ra[k]:>12.4g}")
        else:
            print(f"{k:<46}  not in {'sim' if k not in rb else 'real'}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
