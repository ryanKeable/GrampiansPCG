"""Step 1, second view (same flow field as chi.py): common base level.
Outlet of each dip-slope stream = the first channel cell, going downstream, below ZB m.
Only streams whose channel crosses C3's rows on the dip slope (cols 2800-3000) are kept.
Plots chi-z per basin with a straight-line fit, theta 0.45 and the best collinear theta in 0.1-0.9."""
import json
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from common import load
CELL=10.0; R0,R1,C0,C1=3400,4200,2500,3300; ACRIT=1e4; AOUT=1e5; ZB=330.0
d=np.load("../out/chi_flow.npz"); f,rec,A=d["f"],d["rec"],d["A"]
z=load()[R0:R1,C0:C1]; h,w=z.shape; zf=z.ravel()
rr,cc=np.divmod(np.arange(h*w),w); dist=np.hypot(rr-rr[rec],cc-cc[rec])*CELL
order=np.argsort(f.ravel(),kind="stable")
# outlets: channel cells with z<ZB whose donor (upstream) on the channel is >=ZB, with A>=AOUT
src=(A>=AOUT)&(zf>=ZB)&(zf[rec]<ZB)
# keep those whose upstream channel area lies in C3 rows on the dip slope
outs=[]
for i in np.nonzero(src)[0]:
    outs.append(rec[i])
outs=sorted(set(outs))
basin=np.full(h*w,-1); bid={o:k for k,o in enumerate(outs)}
for o,k in bid.items(): basin[o]=k
for i in order:
    j=rec[i]
    if j!=i and basin[i]<0 and basin[j]>=0 and zf[i]>=ZB or (j!=i and basin[i]<0 and basin[j]>=0 and i in bid):
        basin[i]=basin[j]
ch=(basin>=0)&(A>=ACRIT)
inc3=(rr+R0>=3600)&(rr+R0<4000)&(cc+C0>=2800)&(cc+C0<3000)
keep=[k for k in range(len(outs)) if (ch&inc3&(basin==k)).sum()>=40]
outset=set(outs)
def chi_for(th):
    X=np.zeros(h*w)
    for i in order:
        if basin[i]>=0 and i not in outset: X[i]=X[rec[i]]+(1.0/A[i])**th*dist[i]
    return X
def fits(X):
    out=[]
    for k in keep:
        m=ch&(basin==k); p=np.polyfit(X[m],zf[m],1); pr=np.polyval(p,X[m])
        out.append(dict(k=k,n=int(m.sum()),area_km2=round(float(A[outs[k]]/1e6),3),ksn=round(float(p[0]),2),
            r2=round(float(1-np.sum((zf[m]-pr)**2)/np.sum((zf[m]-zf[m].mean())**2)),3),
            rms_m=round(float(np.sqrt(np.mean((zf[m]-pr)**2))),1),relief_m=round(float(zf[m].max()-zf[m].min()),1)))
    return out
sc={}
for th in np.round(np.arange(0.1,0.95,0.05),2):
    X=chi_for(th); sc[float(th)]=sum(f_["rms_m"]**2*f_["n"] for f_ in fits(X))
best=min(sc,key=sc.get)
res={}
fig,axs=plt.subplots(2,len(keep),figsize=(3.2*len(keep),7),squeeze=False)
for row,th in enumerate((0.45,best)):
    X=chi_for(th); res[str(th)]=fits(X)
    for c,k in enumerate(keep):
        m=ch&(basin==k); ax=axs[row,c]
        ax.plot(X[m],zf[m],".",ms=1.5,color="C0")
        p=np.polyfit(X[m],zf[m],1); xs=np.array([0,X[m].max()]); ax.plot(xs,np.polyval(p,xs),"r-",lw=0.8)
        o=outs[k]; ax.set_title(f"basin {k}, outlet row {o//w+R0}\nA={A[o]/1e6:.2f} km2, theta={th}",fontsize=8)
        ax.tick_params(labelsize=7)
        if c==0: ax.set_ylabel("elevation (m)")
        ax.set_xlabel("chi (m)",fontsize=7)
fig.suptitle(f"C3 dip-slope streams: chi-z per basin, base level {ZB:.0f} m, channels A >= 1e4 m^2; red = best straight line",fontsize=10)
fig.tight_layout(); fig.savefig("../out/chi_z_per_basin.png",dpi=80)
json.dump(dict(ZB=ZB,best_theta=best,scores=sc,keep=keep,fits=res),open("../out/chi2_stats.json","w"),indent=1)
np.savez_compressed("../out/chi2_fields.npz",basin=basin,outs=np.array(outs),keep=np.array(keep))
print("basins kept",keep,"best theta",best)
for t,v in res.items():
    for x in v: print(t,x)
