# Hill ridge long and cross profiles (run from this folder: python c3_hill.py <dem.tif>)
import sys, math, numpy as np
exec(open('c3_floor.py').read().split("print('C3 E,N")[0])
b=c3.reshape(200,2,200,2).mean(axis=(1,3))
def at(x,y): return b[int(y)//20,int(x)//20]
p0=np.array([3100,1350]); p1=np.array([3850,2250]); L=np.linalg.norm(p1-p0)
print('long axis (3100,1350)->(3850,2250)')
for s in np.arange(0,L+1,100):
    p=p0+(p1-p0)*s/L; print(f'{s:5.0f} ({p[0]:.0f},{p[1]:.0f}) {at(*p):.0f}')
print('cross through (3650,2010), bearing 125 (negative = NW)')
for s in range(-500,301,100):
    p=np.array([3650,2010])+s*np.array([math.sin(math.radians(125)),math.cos(math.radians(125))]); print(s, f'({p[0]:.0f},{p[1]:.0f}) {at(*p):.0f}')
