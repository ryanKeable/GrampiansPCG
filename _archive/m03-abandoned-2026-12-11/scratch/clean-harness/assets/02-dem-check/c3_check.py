import sys, math, numpy as np
exec(open('c3_floor.py').read().split("print('C3 E,N")[0])
b=c3.reshape(200,2,200,2).mean(axis=(1,3)); X=np.arange(200)*20
def at(x,y): return b[y//20,x//20]
print('== crest per row (max for x<2200), cliff drop 400 m east of crest, west edge z (x=0..200), west min x<crest')
for y in range(100,4000,200):
    r=b[y//20]; i=r[:110].argmax(); cx=X[i]; cz=r[i]
    east=r[min(i+20,199)]; w=r[:i]
    print(f'y{y:5d} crest x{cx:5d} z{cz:5.0f} | z@+400E {east:4.0f} drop {cz-east:4.0f} | west edge {r[0]:4.0f} | west min {w.min():4.0f} at x{X[w.argmin()]:5d}')
print('== dip slope: z along x=600 and x=800 (local minima = valley floors)')
for xc in (500,800):
    col=b[:,xc//20]; mins=[ (j*20,round(col[j])) for j in range(3,197) if col[j]==col[j-3:j+4].min()]
    print(xc, mins)
print('== hill: cells above thresholds in x>3100,y 1200-3000; extent and elongation')
sub=b[60:150,155:200]
for th in (400,425,450,475):
    yy,xx=np.nonzero(sub>th)
    if len(yy)<3: print(th,'none'); continue
    xs=(xx+155)*20; ys=(yy+60)*20
    cov=np.cov(np.vstack([xs,ys])); ev,evec=np.linalg.eigh(cov)
    ang=math.degrees(math.atan2(evec[0,1],evec[1,1]))%180
    print(th,'cells',len(yy),'x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'elong',round(math.sqrt(ev[1]/ev[0]),2),'axis bearing',round(ang))
print('== SE: z grid x 3000..4000, y 0..1800')
for y in range(1700,-1,-200):
    print(y, ' '.join(f'{at(x,y):4.0f}' for x in range(3000,4000,100)))
print('== apron slope deg along rows, from crest+300 to creek')
for y in (500,1500,2500,3200):
    r=b[y//20]; i=r[:110].argmax(); seg=r[i+15:]; j=seg.argmin()
    d=(seg[0]-seg[j]); L=j*20; print(y,'from',X[i+15],'to',X[i+15+j],'drop',round(d),'over',L,'deg',round(math.degrees(math.atan2(d,L)),1))
