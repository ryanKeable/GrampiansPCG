
import struct, zlib, math, json, os
N=201; SIZE=4000.0; HMAX=320.0
def h(x,y): return 200.0*x/SIZE + 100.0*math.exp(-(((x-3000)**2+(y-1000)**2)/(2*400.0**2)))
rows=[]; vals=[]
for j in range(N):
    y=j*SIZE/(N-1); row=b''
    for i in range(N):
        x=i*SIZE/(N-1); v=round(h(x,y)/HMAX*65535); vals.append(v); row+=struct.pack('>H',v)
    rows.append(b'\x00'+row)
def chunk(t,d): c=struct.pack('>I',len(d))+t+d; return c+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',N,N,16,0,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows),9))+chunk(b'IEND',b'')
d='D:/Unreal/Projects/PGenAusLandscape/Tools/data/spike_heightfield'
os.makedirs(d,exist_ok=True)
open(d+f'/heightfield_{N}.png','wb').write(png)
json.dump({'size_m':SIZE,'samples':N,'cell_m':SIZE/(N-1),'hmax_m':HMAX,'png_value':'h/hmax*65535','formula':'200*x/4000+100*exp(-((x-3000)^2+(y-1000)^2)/(2*400^2)), x east, y north, metres from SW corner','row0':'y=0 (south)'},open(d+f'/heightfield_{N}.json','w'),indent=1)
print(len(png), min(vals), max(vals))
