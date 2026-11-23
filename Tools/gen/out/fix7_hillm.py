"""Reviewer's hill measures: peak in the hill box, area above 420/440 m, trench east of the hill, profiles. Usage: hillm.py tag [tag...]"""
import sys
import numpy as np
from relief import steps

def rc(e, n):  # m east, m north of south edge -> (row, col) north-up 20 m
    return int(round((4000 - n) / 20)), int(round(e / 20))

def m(z, name):
    r0, c0 = rc(3200, 2600); r1, c1 = rc(3850, 1400)
    box = z[r0:r1, c0:c1]
    i = np.unravel_index(np.argmax(box), box.shape)
    tr = z[rc(3700, 2100)[0]:rc(3700, 1900)[0], rc(3700, 0)[1]:rc(3950, 0)[1]].min()
    p2000 = [int(z[rc(e, 2000)]) for e in range(3300, 4000, 100)]
    p3600 = [int(z[rc(3600, n)]) for n in range(1500, 2800, 100)]
    print(f"{name:12s} peak {box.max():.0f} at {3200 + i[1]*20} E {2600 - i[0]*20} N | >420 {(box > 420).sum()*0.0004:.2f} km2 >440 {(box > 440).sum()*0.0004:.2f} | trench min {tr:.0f}")
    print(f"{'':12s} 2000N E3300..3900 {p2000}  3600E N1500..2700 {p3600}")

m(steps.c3(), "C3")
for t in sys.argv[1:]:
    m(np.load(f"gen/out/{t}_z.npy"), t)
