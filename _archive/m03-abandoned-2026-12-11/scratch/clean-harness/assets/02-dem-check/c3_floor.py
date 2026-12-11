import sys, math, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
# VicGrid94 LCC (GRS80)
a=6378137.0; f=1/298.257222101; e=math.sqrt(2*f-f*f)
def m(phi): return math.cos(phi)/math.sqrt(1-e*e*math.sin(phi)**2)
def t(phi): return math.tan(math.pi/4-phi/2)/((1-e*math.sin(phi))/(1+e*math.sin(phi)))**(e/2)
p1,p2,p0=map(math.radians,(-36,-38,-37)); l0=math.radians(145)
n=(math.log(m(p1))-math.log(m(p2)))/(math.log(t(p1))-math.log(t(p2)))
F=m(p1)/(n*t(p1)**n); r0=a*F*t(p0)**n
def fwd(lat,lon):
    phi=math.radians(lat); r=a*F*t(phi)**n; th=n*(math.radians(lon)-l0)
    return 2500000+r*math.sin(th), 2500000+r0-r*math.cos(th)
E,N=fwd(-37.33325,142.50744)
im=Image.open(sys.argv[1]); z=np.array(im,dtype=np.float64)
c0=int(round((E-2000-2249160)/10)); r1=int(round((2498130-(N-2000))/10))
c3=z[r1-400:r1, c0:c0+400][::-1]   # row 0 = south (y=0)
print('C3 E,N centre',round(E),round(N),'min/max',c3.min().round(1),c3.max().round(1))
# summit check: reading says 913 m at (1330,3450)
yy,xx=np.unravel_index(c3.argmax(),c3.shape); print('max at x,y',xx*10,yy*10)
# 20 m block mean
b=c3.reshape(200,2,200,2).mean(axis=(1,3))
print('\nrow y | lowest x, z | width within 5/15 m of lowest (x>1500) | cross-section z at x=1800..3600 step 200')
for y in range(100,4000,300):
    row=b[y//20]; xs=np.arange(200)*20
    sel=xs>=1600; xr=xs[sel]; zr=row[sel]
    i=zr.argmin(); lo=zr[i]
    w5=(zr<lo+5).sum()*20; w15=(zr<lo+15).sum()*20
    prof=' '.join(f'{row[x//20]:.0f}' for x in range(1800,3700,200))
    print(f'{y:5d} | {xr[i]:5d} {lo:6.1f} | {w5:5d} {w15:5d} | {prof}')
